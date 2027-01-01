"""Accent coaching, strict meaning contrasts, scoring and saved feedback in isolated staging."""
import functools, http.server, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"
PRODUCTION = os.getenv("ERMIS_PRODUCTION_CANDIDATE") == "1"
base = origin + ("/" if PRODUCTION else "/staging/independent/")
try:
    with sync_playwright() as p:
        browser = getattr(p, os.getenv("ERMIS_BROWSER", "chromium")).launch(**({"executable_path": os.environ["ERMIS_BROWSER_EXECUTABLE"]} if os.getenv("ERMIS_BROWSER_EXECUTABLE") else {}))
        context = browser.new_context(viewport={"width":390,"height":844} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
        context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
        page = context.new_page()
        errors=[]
        page.on("pageerror", lambda e:errors.append(str(e)))
        page.on("dialog", lambda d:d.accept())
        page.goto(base)
        if not page.evaluate("typeof accentAssessment==='function'"):
            raise AssertionError("Missing accent coaching policy")
            browser.close()
        else:
            def begin(item, mode):
                page.evaluate("(args)=>{show('practice');$('mode').value=args.mode;$('limit').value='5';start(false,[args.item]);}", {"item":item,"mode":mode})
                page.wait_for_function("!!session && !!current && !checked")
                assert page.evaluate("current.q.id")==item
            def answer(value,grade):
                page.locator("#answer").fill(value)
                page.locator("#submitAnswer").click()
                page.wait_for_function("checked")
                ev=page.evaluate("S.events.at(-1)")
                assert ev["grade"]==grade and ev["originalGrade"]==grade and ev["answer"]==value
                return ev
            def finish():
                page.locator('#feedback [data-practice-action="next"]').click()
                page.wait_for_function("!session")
            def coverage(key):
                return page.evaluate("(key)=>sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key===key).count",key)
            # Fresh 0 coverage, real grading and headline.
            begin("ind-noun-50-gr","topic-study")
            ev=answer("το βιβλιο","correct")
            assert ev["help"]=="" and ev["error"]==""
            expect(page.locator("#feedback h3")).to_have_text("Correct")
            expect(page.locator("#feedback .accent-tip")).to_contain_text("το βιβλίο")
            if not PRODUCTION:
                expect(page.locator("#feedback .answer-comparison .accent-tip")).to_contain_text("το βιβλίο")
                expect(page.locator("#feedback .other-answers")).to_have_count(0)
                expect(page.locator("#feedback .accent-tip")).to_have_count(1)
            assert coverage("study")==1
            # Saved checked feedback is restored without regrading or an extra event.
            page.reload()
            page.locator("#homeContinue").click()
            expect(page.locator("#feedback .accent-tip")).to_contain_text("το βιβλίο")
            assert page.evaluate("S.events.length")==1
            finish()
            begin("ind-noun-47-gr","topic-body")
            answer("ο ωμός","partial")
            expect(page.locator("#feedback .accent-contrast")).to_contain_text("ώμος")
            expect(page.locator("#feedback .accent-contrast")).to_contain_text("ωμός")
            assert coverage("body")==0
            finish()
            begin("verb-eimai-0","topic-daily")
            answer("εγω ειμαι","correct")
            expect(page.locator("#feedback .accent-tip")).to_contain_text("εγώ είμαι")
            finish()
            begin("ind-noun-1-gr","topic-home")
            page.locator("#answerHint").click()
            ev=answer("η κουζινα","correct")
            assert ev["help"]=="hint" and coverage("home")==0
            expect(page.locator("#feedback .accent-tip")).to_contain_text("η κουζίνα")
            finish()
            # Exact correct answer has no redundant accent tip.
            begin("ind-noun-47-gr","topic-body")
            answer("ο ώμος","correct")
            expect(page.locator("#feedback .accent-tip")).to_have_count(0)
            assert coverage("body")==1
            finish()
            # Strict uppercase/lowercase and spelling remain covered by the logic suite.
            # Checkpoint keeps coaching hidden until the assessment ends.
            begin("n01","checkpoint")
            assert page.locator("#answerHint").count()==0
            answer("τα βιβλια","correct")
            expect(page.locator("#feedback")).to_contain_text("Feedback after assessment")
            expect(page.locator("#feedback .accent-tip")).to_have_count(0)
            finish()
            details=page.locator('.checkpoint-explanation[data-question-id="n01"]')
            details.locator("summary").click()
            expect(details.locator(".accent-tip")).to_contain_text("τα βιβλία")
            # First-daily counts exclude second shoulder answer; no new scoring contract.
            page.get_by_role("button",name="Progress",exact=True).click()
            expect(page.locator("#progressSummary")).to_contain_text("3 of 5")
            assert page.evaluate("S.events.length")==6
            if not PRODUCTION:
                begin("ind-noun-22-gen","topic-food")
                answer("της πατατας","correct")
                expect(page.locator("#feedback .answer-comparison strong").first).to_have_text("της πατάτας")
                expect(page.locator("#feedback .accent-tip")).to_have_count(1)
                expect(page.locator("#feedback .answer-comparison .pronunciation-reading")).to_have_count(1)
                expect(page.locator("#feedback .other-answers")).to_have_count(0)
                finish()
                for item,mode,typed,target in [
                    ("ind-social-ask-informal","topic-daily","τι κανείς","τι κάνεις"),
                    ("ind-noun-36-pl","topic-body","τα κεφαλιά","τα κεφάλια"),
                    ("verb-milao-2","topic-people","μίλα","μιλά"),
                    ("ind-noun-47-gr","topic-body","ο ωμός","ο ώμος")]:
                    begin(item,mode)
                    answer(typed,"partial")
                    expect(page.locator("#feedback h3")).to_have_text("Almost correct")
                    expect(page.locator("#feedback .accent-contrast strong[lang=el]")).to_have_text(target+";" if typed=="τι κανείς" else target)
                    finish()
                begin("ind-noun-9-gr","topic-home")
                answer("το σπιτι","correct")
                expect(page.locator("#feedback .accent-tip")).to_contain_text("το σπίτι")
            assert not errors,errors
            print("PASS accent coaching: missing/misplaced tonos, meaning contrast, hint, badge/headline eligibility, exact feedback, reload and checkpoint deferral")
            browser.close()
finally:
    server.shutdown()
