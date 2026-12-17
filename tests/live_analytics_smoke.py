"""Explicit opt-in synthetic live QA against deployed Ermis builds.
Every outbound event is tagged at the network boundary before transmission.
No real learner profile, private notes, backups or actual learner answers are used."""
import json, os
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
TARGET=os.environ.get("ERMIS_LIVE_TARGET","legacy-staging")
TARGETS={"legacy-staging":("staging/","staging/index.html","staging"),"independent-staging":("staging/independent/","staging/independent/index.html","staging"),"production":("","index.html","production")}
SUFFIX,SOURCE,ENV=TARGETS[TARGET]
URL="https://aregister-boku.github.io/ermis/"+SUFFIX
API="https://us.i.posthog.com/i/v0/e/"
ALLOWED={"mode","target","page","phase","correct","assisted","seconds","delayed_recall","answered","independent","environment","app_version","$geoip_disable","$process_person_profile"}

def main():
    with sync_playwright() as pw:
        browser=getattr(pw,os.environ.get("ERMIS_BROWSER","chromium")).launch()
        context=browser.new_context()
        sent={}
        violations=[]
        consent=False
        def guard(route):
            u=urlparse(route.request.url)
            if route.request.url==API and route.request.method=="POST":
                try:
                    p=route.request.post_data_json
                    assert consent, "Event before explicit consent or after opt-out"
                    assert set(p["properties"])<=ALLOWED, "Unexpected property"
                    assert p["properties"]["environment"]==ENV
                    assert p["properties"]["$geoip_disable"] is True and p["properties"]["$process_person_profile"] is False
                    p["properties"].update({"synthetic_qa":True,"qa_target":TARGET})
                    sent[p["uuid"]]={k:v for k,v in p.items() if k!="api_key"}
                    route.continue_(post_data=json.dumps(p))
                except Exception as exc:
                    violations.append(str(exc)); route.abort()
                return
            if (u.scheme=="https" and u.netloc=="aregister-boku.github.io" and u.path.startswith("/ermis/") and route.request.method in ("GET","HEAD")) or (route.request.url==API and route.request.method in ("POST","OPTIONS")):
                route.continue_()
            else:
                route.abort()
        context.route("**/*",guard)
        page=context.new_page()
        errors=[]
        accepted=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        def response(res):
            if res.url==API and res.request.method=="POST":
                p=res.request.post_data_json
                if res.ok:
                    accepted.append(sent[p["uuid"]])
                else:
                    print("Analytics HTTP failure:",res.status,flush=True)
        page.on("response",response)
        res=page.goto(URL+"?live_qa="+os.environ.get("GITHUB_RUN_ID","manual"))
        source=(ROOT/SOURCE).read_bytes()
        assert res.body()==source,"Hosted candidate does not match checkout"
        page.wait_for_function("typeof ermisAnalytics!=='undefined'")
        assert not accepted,"Unexpected events before consent"
        consent=True
        page.locator("#ermisAnalyticsNotice [data-ermis-analytics-choice=yes]").click()
        page.wait_for_function("ermisAnalytics.pendingCount()===0",timeout=90000)
        page.locator("#tab-practice").click()
        if page.locator("#changeSetup").is_visible():page.locator("#changeSetup").click()
        page.locator("#mode").select_option("adaptive")
        page.locator("#limit").select_option("5")
        page.locator("#sessionStart").click()
        page.wait_for_function("!startingPractice && !!session && !!current")
        for i in range(5):
            answer="synthetic incorrect answer" if i==0 else page.evaluate("current.q.answers[0]")
            page.locator("#answer").fill(answer)
            page.locator("#submitAnswer").click()
            page.wait_for_function("checked")
            if i==0:
                page.evaluate("""() => {
                    const original=window.prompt;
                    const responses=['partial','Synthetic QA correction'];
                    try {window.prompt=()=>responses.shift();override(session.events.at(-1))}
                    finally {window.prompt=original}
                }""")
            assert page.evaluate("session.max")==5
            page.locator("#feedback [data-practice-action=next]").click()
        expect(page.locator("#completionTitle")).to_contain_text("Review complete")
        page.wait_for_function("ermisAnalytics.pendingCount()===0",timeout=90000)
        names={e["event"] for e in accepted}
        assert {"app_opened","practice_started","question_answered","practice_completed","grading_overridden"}<=names,names
        complete=[e for e in accepted if e["event"]=="practice_completed"]
        assert len(complete)==1 and complete[0]["properties"]["answered"]==5
        assert all(e["properties"]["environment"]==ENV and e["properties"]["synthetic_qa"] is True and e["properties"]["qa_target"]==TARGET for e in accepted)
        assert len({e["distinct_id"] for e in accepted})==1
        assert not any("synthetic incorrect answer" in json.dumps(e) or "Synthetic QA correction" in json.dumps(e) for e in accepted)
        assert not errors,errors
        print("LIVE_QA_RECEIPTS "+json.dumps(accepted),flush=True)
        page.evaluate("ermisAnalytics.choose(false)")
        consent=False
        page.evaluate("ermisAnalytics.capture('app_opened')")
        page.wait_for_timeout(750)
        assert not violations,violations
        assert page.evaluate("ermisAnalytics.pendingCount()")==0
        browser.close()

if __name__=="__main__":main()
