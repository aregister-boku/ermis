"""Hosted ERM-004 verification. Disposable profiles; synthetic records; no server writes."""
import hashlib
import json
import os
import time
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright,expect

URL="https://aregister-boku.github.io/ermis/staging/independent/"
KEY="ermis-independent-staging-v1"
ROOT=Path(__file__).resolve().parents[1]
SOURCE=(ROOT/"staging/independent/index.html").read_bytes()
EXPECTED=hashlib.sha1(b"blob "+str(len(SOURCE)).encode()+b"\0"+SOURCE).hexdigest()
DRAFT="SYNTHETIC_QA_DRAFT"
NOTE="SYNTHETIC_QA_PRIVATE_NOTE"

def state(p):
    return p.evaluate("JSON.parse(localStorage.getItem(KEY))")

def start(p,mode="adaptive",length=20):
    p.locator("#tab-practice").click()
    if p.locator("#changeSetup").is_visible():p.locator("#changeSetup").click()
    p.locator("#mode").select_option(mode)
    p.locator("#limit").select_option(str(length))
    p.locator("#sessionStart").click()
    p.wait_for_function("!startingPractice && !!session && !!current")

def grade(p):
    p.locator("#answer").fill(p.evaluate("current.q.answers[0]"))
    p.locator("#submitAnswer").click()
    p.wait_for_function("checked")

def next_question(p):
    p.locator("#feedback [data-practice-action=next]").click()

def compare(a,b,fields):
    for field in fields:
        assert a[field]==b[field],f"Mismatch in {field}"

def main():
    engine=os.environ.get("ERMIS_BROWSER","chromium")
    mobile=os.environ.get("ERMIS_MOBILE")=="1"
    viewport={"width":390,"height":844} if mobile else {"width":1440,"height":900}
    forbidden=[]
    errors=[]
    with TemporaryDirectory() as tmp,sync_playwright() as pw:
        def open_profile(path):
            ctx=getattr(pw,engine).launch_persistent_context(str(path),headless=True,viewport=viewport,accept_downloads=True)
            # Only read public Ermis content. Never allow a learner-data upload.
            def guard(route):
                u=urlparse(route.request.url)
                if route.request.method not in ("GET","HEAD") or u.scheme!="https" or u.netloc!="aregister-boku.github.io" or not u.path.startswith("/ermis/"):
                    forbidden.append((route.request.method,u.netloc,u.path))
                    route.abort()
                else:route.continue_()
            ctx.route("**/*",guard)
            p=ctx.pages[0] if ctx.pages else ctx.new_page()
            p.on("pageerror",lambda e:errors.append(str(e)))
            p.on("dialog",lambda d:d.accept())
            # Pages deploys independently of the regression workflow. Wait for this exact checkout.
            for attempt in range(25):
                res=p.goto(URL+"?qa_release="+EXPECTED+"&attempt="+str(attempt))
                body=res.body()
                sha=hashlib.sha1(b"blob "+str(len(body)).encode()+b"\0"+body).hexdigest()
                if sha==EXPECTED:break
                if attempt<24:time.sleep(5)
            assert sha==EXPECTED,f"Hosted source mismatch {sha}; expected checked-out staging {EXPECTED}"
            p.wait_for_function("typeof S!=='undefined' && typeof current!=='undefined'")
            assert p.evaluate("KEY") == KEY
            assert p.evaluate("seed.length") == 507
            return ctx,p
        profile=Path(tmp)/"one"
        ctx,p=open_profile(profile)
        assert not state(p)["events"]
        start(p)
        for _ in range(20):grade(p);next_question(p)
        expect(p.locator("#completionTitle")).to_be_visible()
        p.evaluate("""() => {
            S.lessons.push({id:'qa-hosted-note',date:'2026-12-01',title:'Synthetic QA class',
            topics:'Synthetic practice',changes:'',review:'',privateNote:'SYNTHETIC_QA_PRIVATE_NOTE',skills:['Vocabulary']});
            setCycleStart('2026-12-01');
        }""")
        original=state(p)
        assert len(original["events"])==20 and len(original["sessions"])==1
        assert original["cycleStart"]=="2026-12-01"
        assert original["lessons"][0]["privateNote"]==NOTE
        assert not p.evaluate("JSON.stringify(publicLesson(S.lessons[0])).includes('SYNTHETIC_QA_PRIVATE_NOTE')")
        p.reload()
        compare(original,state(p),("events","sessions","lessons","cycleStart"))
        print("PASS hosted 20-answer session, notes, cycle date and refresh",flush=True)
        ctx.close()
        ctx,p=open_profile(profile)
        compare(original,state(p),("events","sessions","lessons","cycleStart"))
        print("PASS full browser close/reopen",flush=True)
        start(p,"topic-body",5)
        grade(p);next_question(p)
        p.locator("#answer").fill(DRAFT)
        before=state(p)
        p.reload()
        p.locator("#tab-practice").click()
        expect(p.locator("#answer")).to_have_value(DRAFT)
        compare(before,state(p),("events","sessions","lessons","cycleStart"))
        ctx.close()
        ctx,p=open_profile(profile)
        p.locator("#tab-practice").click()
        expect(p.locator("#answer")).to_have_value(DRAFT)
        compare(before,state(p),("events","sessions","lessons","cycleStart"))
        print("PASS hosted draft refresh and full browser restart",flush=True)
        p.evaluate("show('log')")
        with p.expect_download() as d:p.get_by_role("button",name="Download backup").click()
        backup=Path(d.value.path()).read_bytes()
        # Produce a deliberately mixed-scope test backup without touching the saved original.
        mixed=json.loads(backup)
        mixed["activePractice"]["current"]["item"]=p.evaluate("S.bank.find(q=>!q.preview&&!topicMatch(q,'topic-body')).id")
        ctx.close()
        profile2=Path(tmp)/"two"
        ctx,p=open_profile(profile2)
        assert not state(p)["events"] and not state(p)["lessons"]
        p.evaluate("show('log')")
        for _ in range(2):
            p.locator("#restore").set_input_files({"name":"synthetic.json","mimeType":"application/json","buffer":backup})
            expect(p.locator("#backupStatus")).to_contain_text("successfully")
            compare(before,state(p),("events","sessions","lessons","cycleStart"))
        ctx.close()
        ctx,p=open_profile(profile2)
        compare(before,state(p),("events","sessions","lessons","cycleStart"))
        p.locator("#tab-practice").click()
        expect(p.locator("#answer")).to_have_value(DRAFT)
        print("PASS fresh profile isolation, repeated backup import and post-restore full restart",flush=True)
        ctx.close()
        # Third profile isolates the incompatible session scenario from the successful restore.
        ctx,p=open_profile(Path(tmp)/"three")
        p.evaluate("show('log')")
        p.locator("#restore").set_input_files({"name":"mixed-scope.json","mimeType":"application/json","buffer":json.dumps(mixed).encode()})
        expect(p.locator("#backupStatus")).to_contain_text("successfully")
        assert p.evaluate("S.archivedPractice.some(x=>x.snapshot.draft==='SYNTHETIC_QA_DRAFT')")
        assert not p.evaluate("!!S.activePractice")
        p.reload()
        assert p.evaluate("S.archivedPractice.some(x=>x.snapshot.draft==='SYNTHETIC_QA_DRAFT')")
        compare(before,state(p),("events","lessons","cycleStart"))
        start(p,"topic-body",5)
        assert p.evaluate("[current,...session.queue].every(x=>topicMatch(x.q,session.mode))")
        print("PASS hosted mixed-scope backup import retains history and requires fresh queue",flush=True)
        ctx.close()
    assert not forbidden,f"Unexpected network requests: {forbidden}"
    assert not errors,"Uncaught page errors: "+str(errors)
    print("HOSTED ERM-004 PASS: isolated profiles, exact release SHA, no attempted remote writes",flush=True)

if __name__=="__main__":main()
