"""Fresh-profile weekly lesson regression; synthetic state only, no external traffic."""
import functools,http.server,os,threading
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
base=origin+"/staging/independent/"
try:
    with sync_playwright() as p:
        browser=getattr(p,os.getenv("ERMIS_BROWSER","chromium")).launch()
        context=browser.new_context(viewport={"width":390,"height":844} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
        context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("dialog",lambda d:d.accept())
        page.goto(base)
        expect(page.locator(".release-version")).to_contain_text("weekly practice candidate")
        page.get_by_role("button",name="Practice",exact=True).click()
        page.locator("#mode").select_option("lesson")
        expect(page.locator("#weeklyTopicPicker")).to_be_visible()
        page.locator("#limit").select_option("5")
        page.locator("#sessionStart").click()
        expect(page.locator("#startStatus")).to_contain_text("Choose a topic")
        expect(page.locator("#weeklyTopic")).to_be_focused()
        page.locator("#weeklyTopic").select_option("topic-body")
        page.locator("#sessionStart").click()
        page.wait_for_function("!!session && !!current && !startingPractice")
        assert page.evaluate("session.mode==='lesson' && session.target===5 && [current,...session.queue].every(x=>x.q.topic==='body')")
        assert page.evaluate("lessonFocus[0]==='topic-body'")
        original_ids=page.evaluate('[current,...session.queue].map(x=>x.q.id)')
        assert page.evaluate('new Set([current,...session.queue].map(x=>shortWordKey(x.q))).size===5')
        expect(page.locator("#lessonFocusLabel")).to_contain_text("Body and movement")
        page.locator("#answer").fill("synthetic draft")
        page.reload()
        page.wait_for_function("!!session && !!current")
        page.get_by_role("button",name="Practice",exact=True).click()
        expect(page.locator("#answer")).to_have_value("synthetic draft")
        assert page.evaluate("session.mode==='lesson' && lessonFocus[0]==='topic-body' && [current,...session.queue].every(x=>x.q.topic==='body')")
        page.locator("#answer").fill("incorrect synthetic")
        page.locator("#submitAnswer").click()
        page.wait_for_function("checked")
        assert page.evaluate("[current,...session.queue].every(x=>x.q.topic==='body')")
        assert page.evaluate("session.reinforcements===0 && session.target===5 && session.max===5")
        assert page.evaluate("[current,...session.queue].map(x=>x.q.id)")==original_ids
        for i in range(1,5):
            page.locator('#feedback [data-practice-action="next"]').click()
            assert page.evaluate("current.q.id")==original_ids[i]
            if i==1:
                page.locator("#answerHint").click()
            page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
            page.locator("#submitAnswer").click()
            page.wait_for_function("checked")
            assert page.evaluate("session.reinforcements===0 && session.max===5")
        page.locator('#feedback [data-practice-action="next"]').click()
        page.wait_for_function("!session")
        expect(page.get_by_role("heading",name="Review complete")).to_be_visible()
        expect(page.get_by_role("button",name="Review my mistakes")).to_be_visible()
        assert page.evaluate("S.sessions.at(-1).n===5 && S.sessions.at(-1).completed")
        page.evaluate("""() => {S.lessons.push({id:'synthetic-lesson',date:today(),title:'Sample class',topics:'Present tense',changes:'',review:'',privateNote:'',skills:['Present tense']});save();show('lessons')}""")
        page.get_by_text("My personal lesson history",exact=True).click()
        page.locator("#lessonHistory [data-practice]").click()
        expect(page.locator("#weeklyTopic")).to_have_value("")
        page.locator("#limit").select_option("5")
        page.locator("#sessionStart").click()
        page.wait_for_function("!!session && !!current && !startingPractice")
        assert page.evaluate("session.mode==='lesson' && [current,...session.queue].every(x=>x.q.skill==='Present tense')")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        assert not errors,errors
        browser.close()
        print("PASS fresh weekly topic selection, empty state, scoped practice/reinforcement, refresh recovery, saved lesson workflow")
finally:
    server.shutdown()
