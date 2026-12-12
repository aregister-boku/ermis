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
    return result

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
    if violations or keyboard_failures or report["errors"]:raise SystemExit(1)

if __name__=="__main__":
    main()
