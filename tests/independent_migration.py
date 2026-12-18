"""Same-origin explicit backup migration/rollback rehearsal using actual checked-in apps.
Synthetic disposable profiles only. No external network, no deployment changes."""
import json, os, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
ORIGIN="https://ermis-migration.invalid"
PRODUCTION=os.environ.get("ERMIS_PRODUCTION_CANDIDATE")=="1"
OLD_BYTES=subprocess.check_output(["git","show","4ab4d0a6b5f75e37efafdcb78dd5c98b6f0b15e8:index.html"],cwd=ROOT)
NEW=ROOT/("index.html" if PRODUCTION else "staging/independent/index.html")
OLD_KEY="athena-class-v1"
NEW_KEY="ermis-independent-production-v1" if PRODUCTION else "ermis-independent-staging-v1"
DRAFT="SYNTHETIC_MIGRATION_DRAFT"
NOTE="SYNTHETIC_MIGRATION_NOTE"
def state(page,key):
    return page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))",key)
def start(page,mode,length=5):
    page.locator("#tab-practice").click()
    if page.locator("#changeSetup").is_visible():page.locator("#changeSetup").click()
    page.locator("#mode").select_option(mode)
    page.locator("#limit").select_option(str(length))
    page.locator("#sessionStart").click()
    page.wait_for_function("!startingPractice && !!session && !!current")
def grade(page):
    page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
    page.locator("#submitAnswer").click()
    page.wait_for_function("checked")
    page.locator("#feedback [data-practice-action=next]").click()
def export(page):
    page.evaluate("show('log')")
    with page.expect_download() as d:
        page.get_by_role("button",name="Download backup").click()
    return Path(d.value.path()).read_bytes()
def load(page,which):
    page.goto(ORIGIN+which)
    page.wait_for_function("typeof S!=='undefined' && typeof current!=='undefined'")
def compare(old,new):
    for field in ("events","sessions","lessons","cycleStart"):
        assert old[field]==new[field],field
def main():
    with sync_playwright() as pw:
        browser=getattr(pw,os.environ.get("ERMIS_BROWSER","chromium")).launch()
        ctx=browser.new_context(accept_downloads=True,viewport={"width":390,"height":844} if os.environ.get("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
        errors=[]
        def route(r):
            if r.request.url==ORIGIN+"/old":r.fulfill(status=200,content_type="text/html; charset=utf-8",body=OLD_BYTES)
            elif r.request.url==ORIGIN+"/new":r.fulfill(status=200,content_type="text/html; charset=utf-8",body=NEW.read_bytes())
            elif r.request.url.startswith(ORIGIN+"/"):r.fulfill(status=404,body="")
            else:r.abort()
        ctx.route("**/*",route)
        p=ctx.new_page()
        p.on("pageerror",lambda e:errors.append(str(e)))
        p.on("dialog",lambda d:d.accept())
        load(p,"/old")
        assert p.evaluate("KEY")==OLD_KEY and p.evaluate("seed.length")==853
        start(p,"adaptive")
        for _ in range(5):grade(p)
        expect(p.locator("#completionTitle")).to_be_visible()
        p.evaluate("""() => {
          S.lessons.push({id:'synthetic-migration-note',date:'2026-12-01',title:'Synthetic migration',topics:'Synthetic practice',changes:'',review:'',privateNote:'SYNTHETIC_MIGRATION_NOTE',skills:['Vocabulary']});
          setCycleStart('2026-12-01');
        }""")
        start(p,"textbook7")
        grade(p)
        p.locator("#answer").fill(DRAFT)
        backup=export(p)
        # Export navigates away from practice and persists the paused clock.
        # Capture the baseline after that legitimate legacy-side write.
        old=state(p,OLD_KEY)
        compare(old,json.loads(backup))
        assert json.loads(backup)["activePractice"]["draft"]==DRAFT
        assert len(old["events"])==6 and old["activePractice"]["draft"]==DRAFT
        load(p,"/new")
        assert p.evaluate("KEY")==NEW_KEY and p.evaluate("seed.length")==517
        assert not state(p,NEW_KEY)["events"]
        p.evaluate("show('log')")
        for _ in range(2):
            p.locator("#restore").set_input_files({"name":"synthetic-legacy.json","mimeType":"application/json","buffer":backup})
            expect(p.locator("#backupStatus")).to_contain_text("successfully")
        migrated=state(p,NEW_KEY)
        compare(old,migrated)
        assert p.evaluate("S.bank.length===517 && S.bank.every(q=>seedIDs.has(q.id))")
        assert migrated["bank"]==[], "Built-in bank must be regenerated, not duplicated in local storage"
        assert not migrated.get("activePractice")
        assert len(migrated["archivedPractice"])==1
        assert migrated["archivedPractice"][0]["snapshot"]["draft"]==DRAFT
        assert state(p,OLD_KEY)==old,"legacy storage modified"
        p.reload()
        compare(old,state(p,NEW_KEY))
        start(p,"topic-body")
        grade(p)
        assert len(state(p,NEW_KEY)["events"])==7
        new_backup=export(p)
        assert len(json.loads(new_backup)["events"])==7
        load(p,"/old")
        compare(old,state(p,OLD_KEY))
        p.locator("#tab-practice").click()
        expect(p.locator("#answer")).to_have_value(DRAFT)
        assert len(state(p,NEW_KEY)["events"])==7
        assert not errors,errors
        print("PASS actual legacy export, candidate import twice, history/retired draft preservation, new practice, isolated rollback and retained new backup",flush=True)
        ctx.close()
        browser.close()
if __name__=="__main__":main()
