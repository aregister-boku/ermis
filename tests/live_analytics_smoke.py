"""Explicit live staging QA: synthetic practice only; sends real opt-in test events to PostHog.
No production traffic, private notes, backups, or actual learner answers are transmitted.
"""
import hashlib, json, os
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
URL="https://aregister-boku.github.io/ermis/staging/"
API="https://us.i.posthog.com/i/v0/e/"
KEY="ermis-staging-class-v1"

def main():
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        context=browser.new_context()
        def guard(route):
            u=urlparse(route.request.url)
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
                    accepted.append({"event":p["event"],"uuid":p["uuid"],"timestamp":p["timestamp"],"distinct_id":p["distinct_id"],"properties":p["properties"]})
                else:
                    print("Analytics HTTP failure:",res.status,flush=True)
        page.on("response",response)
        res=page.goto(URL+"?live_qa="+os.environ.get("GITHUB_RUN_ID","manual"))
        source=(ROOT/"staging/index.html").read_bytes()
        assert res.body()==source,"Hosted candidate does not match checkout"
        page.wait_for_function("typeof ermisAnalytics!=='undefined'")
        assert not accepted,"Unexpected events before consent"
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
        assert all(e["properties"]["environment"]=="staging" for e in accepted)
        assert len({e["distinct_id"] for e in accepted})==1
        assert not any("synthetic incorrect answer" in json.dumps(e) or "Synthetic QA correction" in json.dumps(e) for e in accepted)
        assert not errors,errors
        print("LIVE_QA_RECEIPTS "+json.dumps(accepted),flush=True)
        page.evaluate("ermisAnalytics.choose(false)")
        assert page.evaluate("ermisAnalytics.pendingCount()")==0
        browser.close()

if __name__=="__main__":main()
