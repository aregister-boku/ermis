"""Accessibility audit against WCAG 2.2 A/AA axe rules, using synthetic data only.
Run after npm install --no-save --ignore-scripts --package-lock=false axe-core@4.10.2.
This is not a WCAG conformance certification; human keyboard/screen-reader review remains.
"""
import functools
import http.server
import json
import os
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
AXE=ROOT/"node_modules"/"axe-core"/"axe.min.js"
REPORT=ROOT/"accessibility-report.json"
TAGS=["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def audit(page,state,report):
    page.add_script_tag(path=str(AXE))
    result=page.evaluate("""async tags => {
        const r=await axe.run(document,{runOnly:{type:'tag',values:tags}});
        return {passes:r.passes.map(x=>x.id),incomplete:r.incomplete.map(x=>({id:x.id,impact:x.impact,nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})),
          violations:r.violations.map(x=>({id:x.id,impact:x.impact,description:x.description,helpUrl:x.helpUrl,nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}))};
    }""",TAGS)
    report["states"].append({"state":state,**result})
    print(f"AXE {state}: {len(result['passes'])} rules passed, {len(result['violations'])} violations, {len(result['incomplete'])} manual-review rules",flush=True)
    for v in result["violations"]:
        print(f"  {v['impact']} {v['id']}: {len(v['nodes'])} nodes; {v['nodes'][0]['target']}",flush=True)
    for item in result["incomplete"]:
        print("MANUAL REVIEW "+json.dumps({"state":state,**item},ensure_ascii=False),flush=True)
    recheck_contrast(page,state,result,report)
    if state in ("home","active-question","previous-answer-dialog","answer-history-and-backup","checkpoint-completion"):
        inspect_layout(page,state,report)
    return result


def inspect_layout(page,state,report):
    original=page.viewport_size
    for width in (320,390):
        page.set_viewport_size({"width":width,"height":844})
        result=page.evaluate("""() => {
            const visible=e=>e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';
            const root=document.documentElement;
            const tables=[...document.querySelectorAll('table')].filter(visible).map(t=>{
                const ancestors=[];for(let p=t.parentElement;p;p=p.parentElement)ancestors.push(p);
                const scroll=ancestors.find(e=>['auto','scroll'].includes(getComputedStyle(e).overflowX)&&e.scrollWidth>e.clientWidth+1);
                if(!scroll)return {width:Math.round(t.getBoundingClientRect().width),fits:t.getBoundingClientRect().width<=innerWidth+1,scrollable:false};
                const before=scroll.scrollLeft;scroll.scrollLeft=scroll.scrollWidth;const right=scroll.scrollLeft;
                const accessible=t.getBoundingClientRect().right<=scroll.getBoundingClientRect().right+2;
                scroll.scrollLeft=before;
                return {width:Math.round(t.getBoundingClientRect().width),scrollable:true,rightEdgeReachable:accessible,maxScroll:right};
            });
            const d=document.getElementById('previousAnswerDialog');
            const box=d?.open?d.getBoundingClientRect():null;
            return {pageWidth:root.scrollWidth,viewport:innerWidth,pageFits:root.scrollWidth<=innerWidth+1,
                dialogFits:!box||(box.left>=-1&&box.right<=innerWidth+1),tables};
        }""")
        report.setdefault("layout",[]).append({"state":state,"width":width,**result})
        print("REFLOW "+json.dumps({"state":state,"width":width,**result}),flush=True)
        page.set_viewport_size(original)



def recheck_contrast(page,state,result,report):
    # Axe can mark offscreen/partially clipped text incomplete. Re-evaluate
    # each flagged element after bringing it into view, without modifying CSS.
    checks=[]
    for rule in result["incomplete"]:
        if rule["id"]!="color-contrast":continue
        for n in rule["nodes"]:
            if len(n["target"])!=1:
                checks.append({"target":n["target"],"outcome":"manual","reason":"complex selector"})
                continue
            selector=n["target"][0]
            finding=page.evaluate("""async selector=>{
                const el=document.querySelector(selector);
                if(!el)return {outcome:'manual',reason:'node unavailable'};
                if(el.closest('[aria-hidden="true"]')&&!el.closest('button[aria-hidden="true"]')){
                    return {outcome:'decorative-review',reason:'aria-hidden element; verify no meaning depends on it'};
                }
                const scrollers=[];for(let p=el.parentElement;p;p=p.parentElement)scrollers.push([p,p.scrollLeft,p.scrollTop]);
                const win=[scrollX,scrollY];
                try{
                    el.scrollIntoView({block:'center',inline:'center',behavior:'instant'});
                    const r=await axe.run(el,{runOnly:{type:'rule',values:['color-contrast']}});
                    const contains=items=>items.some(rule=>rule.nodes.some(n=>n.target.some(t=>typeof t==='string'&&(t===selector||document.querySelector(t)===el))));
                    if(contains(r.violations))return {outcome:'violation'};
                    if(contains(r.passes))return {outcome:'pass'};
                    return {outcome:'manual',reason:'axe did not conclusively classify the target'};
                }catch(e){return {outcome:'manual',reason:String(e)}}
                finally{
                    for(const [p,x,y] of scrollers){p.scrollLeft=x;p.scrollTop=y}
                    window.scrollTo(...win)
                }
            }""",selector)
            checks.append({"target":n["target"],**finding})
    if checks:
        report.setdefault("contrastRechecks",[]).append({"state":state,"checks":checks})
        print("CONTRAST RECHECK "+json.dumps({"state":state,"checks":checks},ensure_ascii=False),flush=True)


def main():
    engine=os.environ.get("ERMIS_BROWSER","chromium")
    mobile=os.environ.get("ERMIS_MOBILE")=="1"
    viewport={"width":390,"height":844} if mobile else {"width":1440,"height":900}
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Handler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    report={"engine":engine,"viewport":viewport,"tags":TAGS,"states":[],"keyboard":[],"errors":[]}
    try:
        with sync_playwright() as pw:
            browser=getattr(pw,engine).launch()
            with browser.new_context(viewport=viewport) as context:
                p=context.new_page()
                p.on("pageerror",lambda e:report["errors"].append(str(e)))
                p.on("dialog",lambda d:d.accept())
                p.goto(f"http://127.0.0.1:{server.server_port}/")
                p.wait_for_function("typeof S !== 'undefined'")
                audit(p,"home",report)
                p.locator("#tab-practice").click()
                audit(p,"practice-setup",report)
                p.locator("#mode").select_option("adaptive")
                p.locator("#limit").select_option("5")
                p.locator("#sessionStart").click()
                p.wait_for_function("!startingPractice && !!current")
                audit(p,"active-question",report)
                p.locator("#answer").focus()
                p.keyboard.type("synthetic wrong answer")
                p.keyboard.press("Enter")
                p.wait_for_function("checked")
                report["keyboard"].append({"check":"Enter submits and grades","pass":True})
                audit(p,"incorrect-feedback",report)
                p.locator("#feedback [data-practice-action=next]").focus()
                p.keyboard.press("Enter")
                p.locator("#answerForm [data-practice-action=previous]").focus()
                p.keyboard.press("Enter")
                p.locator("#previousAnswerDialog").wait_for(state="visible")
                audit(p,"previous-answer-dialog",report)
                # Escape and focus restoration are recorded separately from axe findings.
                p.keyboard.press("Escape")
                dialog_closed=not p.locator("#previousAnswerDialog").is_visible()
                report["keyboard"].append({"check":"Escape closes answer review","pass":dialog_closed})
                if not dialog_closed:
                    p.locator("#previousAnswerDialog").evaluate("(d)=>d.close()")
                focus=p.evaluate("document.activeElement?.outerHTML?.slice(0,300)")
                report["keyboard"].append({"check":"Focus returned to previous-answer trigger","pass":bool(p.evaluate("document.activeElement?.matches('[data-practice-action=previous]')")),"observed":focus})
                for state,tab in [("lessons","lessons"),("progress","dashboard"),("help","help")]:
                    if tab=="help" and p.locator("#moreButton").count(): p.locator("#moreButton").click()
                    p.locator("#tab-"+tab).click()
                    audit(p,state,report)
                p.evaluate("show('log')")
                audit(p,"answer-history-and-backup",report)
                p.evaluate("show('practice')")
                if p.locator("#changeSetup").is_visible():p.locator("#changeSetup").click()
                p.locator("#mode").select_option("checkpoint")
                p.locator("#limit").select_option("5")
                p.locator("#sessionStart").click()
                p.wait_for_function("!startingPractice && !!current && session.mode==='checkpoint'")
                audit(p,"checkpoint-question",report)
                for _ in range(5):
                    p.locator("#answer").fill(p.evaluate("current.q.answers[0]"))
                    p.locator("#submitAnswer").click()
                    p.wait_for_function("checked")
                    p.locator("#feedback [data-practice-action=next]").click()
                p.locator("#completionTitle").wait_for(state="visible")
                audit(p,"checkpoint-completion",report)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    violations=sum(len(s["violations"]) for s in report["states"])
    keyboard_failures=sum(not k["pass"] for k in report["keyboard"])
    print(f"AUDIT SUMMARY: {len(report['states'])} states; {violations} rule-state violations; {keyboard_failures} keyboard failures; {len(report['errors'])} page errors",flush=True)
    layout_failures=[x for x in report.get("layout",[]) if not x["pageFits"] or not x["dialogFits"] or any((t.get("scrollable") and not t.get("rightEdgeReachable")) or (not t.get("scrollable") and not t.get("fits")) for t in x["tables"])]
    print("REFLOW SUMMARY "+json.dumps({"checks":len(report.get("layout",[])),"failures":layout_failures}),flush=True)
    contrast=[x for group in report.get("contrastRechecks",[]) for x in group["checks"]]
    contrast_counts={k:sum(x["outcome"]==k for x in contrast) for k in ("pass","violation","manual","decorative-review")}
    print("CONTRAST RECHECK SUMMARY "+json.dumps(contrast_counts),flush=True)
    if violations or keyboard_failures or report["errors"] or layout_failures or contrast_counts["violation"]:raise SystemExit(1)

if __name__=="__main__":
    main()
