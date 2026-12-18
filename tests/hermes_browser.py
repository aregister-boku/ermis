"""Browser acceptance for the draft Meeting Hermes prototype, no internet or learner data."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import threading
from playwright.sync_api import sync_playwright, expect
ROOT = Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *_): pass
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"
production = os.getenv("ERMIS_HERMES_TARGET") == "production"
base = origin + ("/" if production else "/staging/independent/")
try:
    with sync_playwright() as p:
        browser = getattr(p, os.getenv("ERMIS_BROWSER", "chromium")).launch()
        mobile = os.getenv("ERMIS_MOBILE") == "1"
        context = browser.new_context(viewport={"width":390 if mobile else 1440,"height":844 if mobile else 1000})
        page = context.new_page()
        errors, external = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        def route(r):
            if r.request.url.startswith(origin+"/"): r.continue_()
            else:
                external.append(r.request.url)
                r.abort()
        page.route("**/*", route)
        if not production:
            page.goto(base+"characters/hermes/preview.html")
            assert page.locator("tbody tr").count() == 7
            assert page.evaluate("[...document.images].every(i => i.complete && i.naturalWidth > 0)")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            print("PASS character preview image loading and viewport")
        page.add_init_script("""(() => {
          window.__speechCalls=[];
          Object.defineProperty(window,"speechSynthesis",{configurable:true,value:{
             getVoices:()=>[{lang:"el-GR",localService:true}],cancel(){},
             speak(u){window.__speechCalls.push({text:u.text,lang:u.lang,rate:u.rate});u.onstart?.();u.onend?.();}
          }});
          Object.defineProperty(window,"SpeechSynthesisUtterance",{configurable:true,value:class {constructor(text){this.text=text;}}});
        })()""")
        page.goto(base+"conversation/index.html")
        expect(page.get_by_role("heading", name="Talk to Ermis")).to_be_visible()
        assert page.evaluate("[...document.images].filter(i => !i.closest(\"[hidden]\")).every(i => i.complete && i.naturalWidth > 0)")
        page.get_by_role("button",name="Start conversation").click()
        expect(page.locator("#answer")).to_be_focused()
        page.get_by_role("button",name="Listen to Greek: Γεια σου! Είμαι ο Ερμής.").click()
        assert page.evaluate("window.__speechCalls[0].lang") == "el-GR"
        assert page.evaluate("window.__speechCalls[0].text") == "Γεια σου! Είμαι ο Ερμής."
        expect(page.locator(".pronunciation-cue").first).to_contain_text("Pronunciation: YA soo!")
        expect(page.locator(".pronunciation-cue").first).to_be_visible()
        print("PASS authored Greek speech control and immediately visible written cue (mock speech API)")
        def answer(text):
            page.locator("#answer").fill(text)
            page.get_by_role("button",name="Send").click()
        answer("μήλο")
        expect(page.locator("#feedback")).to_contain_text("cannot evaluate")
        expect(page.locator("#transcript")).to_contain_text("Can you say it another way?")
        expect(page.locator("#suggestion")).to_contain_text("Γεια σου!")
        expect(page.locator("#suggestion")).to_contain_text("Hello!")
        expect(page.locator("#suggestion .pronunciation-cue")).to_be_visible()
        expect(page.locator("#suggestion .pronunciation-cue")).to_contain_text("Pronunciation: YA soo!")
        page.locator("#suggestion").get_by_role("button",name="Listen to Greek: Γεια σου!").click()
        assert page.evaluate("window.__speechCalls.at(-1).text") == "Γεια σου!"
        page.get_by_role("button",name="Use example").click()
        expect(page.locator("#answer")).to_have_value("Γεια σου!")
        page.get_by_role("button",name="Send").click()
        expect(page.locator("#suggestion")).to_be_hidden()
        expect(page.locator("#feedback")).to_contain_text("Supported response")
        page.get_by_role("button",name="Continue").click()
        for text in ["Με λένε Άννα","Καλά, ευχαριστώ","Αντίο"]:
            answer(text)
            page.get_by_role("button",name="Continue").click()
        expect(page.locator("#reviewTitle")).to_have_text("Conversation complete")
        expect(page.locator("#reviewStats")).to_contain_text("4 of 4")
        expect(page.locator("#reviewStats")).to_contain_text("1 assisted")
        expect(page.locator("#reviewStats")).to_contain_text("1 turns with unsupported")
        expect(page.locator("#reviewTurns")).to_contain_text("Not evaluated")
        expect(page.locator("#reviewTurns .pronunciation-cue").first).to_be_visible()
        print("PASS guided hint/retry/completion/review")
        page.get_by_role("button",name="Practice again").click()
        page.locator('input[value="independent"]').check()
        page.get_by_role("button",name="Start conversation").click()
        expect(page.locator("#assistance")).to_be_hidden()
        expect(page.locator("#transcript .pronunciation-cue")).to_have_count(0)
        expect(page.get_by_role("button",name="Listen to Greek: Γεια σου! Είμαι ο Ερμής.")).to_be_visible()
        answer("μήλο")
        expect(page.locator("#feedback")).to_have_text("Response recorded.")
        expect(page.locator("#suggestion")).to_be_hidden()
        expect(page.get_by_role("button",name="Continue")).to_be_visible()
        page.get_by_role("button",name="Continue").click()
        answer("Με λένε Άννα")
        expect(page.locator("#feedback")).to_have_text("Response recorded.")
        page.get_by_role("button",name="Continue").click()
        assert page.locator("#transcript img").evaluate_all("imgs=>imgs.every(i=>i.src.endsWith('hermes-neutral.webp'))")
        page.get_by_role("button",name="Move on").click()
        answer("Αντίο")
        page.get_by_role("button",name="Continue").click()
        expect(page.locator("#reviewTurns")).to_contain_text("Not evaluated")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.evaluate("localStorage.length===0 && sessionStorage.length===0")
        if not production:
            page.goto(base+"conversation/index.html")
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεαι σου!")
            expect(page.locator("#feedback")).to_contain_text("Small spelling correction: Γεια σου!")
            expect(page.get_by_role("button",name="Continue")).to_be_visible()
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#transcript")).to_contain_text("Πώς σε λένε;")
            answer("Με λένε Άννα")
            page.get_by_role("button",name="Continue").click()
            answer("Καλά")
            page.get_by_role("button",name="Continue").click()
            answer("Αντίο")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewTurns")).to_contain_text("Greeting recognized; spelling differs")
            expect(page.locator("#reviewStats")).to_contain_text("0 turns with unsupported responses")
            print("PASS transposed greeting spelling correction, progression and review")
        assert not external, external
        assert not errors, errors
        print("PASS independent uniform submission, neutral avatars, skip, review, no storage or external requests")
        for mode in ["guided", "independent"]:
            page.get_by_role("button",name="Practice again").click()
            page.locator(f'input[value="{mode}"]').check()
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεια σου! Είμαι η Μαρια")
            expect(page.locator("#feedback")).to_contain_text("Introduction pattern recognized" if mode=="guided" else "Response recorded.")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#progress")).to_have_text("Turn 2 of 3")
            expect(page.locator("#transcript")).to_contain_text("Χάρηκα! Τι κάνεις;")
            expect(page.locator("#transcript")).not_to_contain_text("Πώς σε λένε;")
            for response in ["Καλά, ευχαριστώ","Αντίο"]:
                answer(response)
                page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewStats")).to_contain_text("3 of 3 turns completed")
            expect(page.locator("#reviewStats")).to_contain_text("1 introductions recognized")
            expect(page.locator("#reviewTurns")).not_to_contain_text("Not evaluated")
        if not production:
            page.goto(base+"conversation/index.html")
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεαι σου!")
            expect(page.locator("#feedback")).to_contain_text("Small spelling correction: Γεια σου!")
            expect(page.get_by_role("button",name="Continue")).to_be_visible()
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#transcript")).to_contain_text("Πώς σε λένε;")
            answer("Με λένε Άννα")
            page.get_by_role("button",name="Continue").click()
            answer("Καλά")
            page.get_by_role("button",name="Continue").click()
            answer("Αντίο")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewTurns")).to_contain_text("Greeting recognized; spelling differs")
            expect(page.locator("#reviewStats")).to_contain_text("0 turns with unsupported responses")
            print("PASS transposed greeting spelling correction, progression and review")
        assert not external, external
        assert not errors, errors
        print("PASS combined greeting and introduction, context-aware branching in both modes")
        for mode in ["guided", "independent"]:
            page.get_by_role("button",name="Practice again").click()
            page.locator('input[value="getting-to-know-you"]').check()
            page.locator(f'input[value="{mode}"]').check()
            page.get_by_role("button",name="Start conversation").click()
            expect(page.locator("#scenarioTitle")).to_have_text("Getting to know you")
            expect(page.locator("#progress")).to_have_text("Turn 1 of 9")
            answer("Γεια σου! Είμαι η Μαρία")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#progress")).to_have_text("Turn 2 of 8")
            answer("Καλά, ευχαριστώ. Εσύ;")
            expect(page.locator("#transcript")).to_contain_text("Εγώ είμαι καλά, ευχαριστώ!")
            page.get_by_role("button",name="Continue").click()
            answer("Είμαι από την Αμερική. Εσύ;")
            expect(page.locator("#transcript")).to_contain_text("Είμαι από την Ελλάδα!")
            page.get_by_role("button",name="Continue").click()
            for response in ["Μένω στο Ντένβερ","Μιλάω λίγο ελληνικά","Μου αρέσει να διαβάζω","Πίνω καφέ","Αντίο"]:
                answer(response)
                page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewStats")).to_contain_text("8 of 8 turns completed")
            expect(page.locator("#reviewTurns")).not_to_contain_text("Not evaluated")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if not production:
            page.goto(base+"conversation/index.html")
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεαι σου!")
            expect(page.locator("#feedback")).to_contain_text("Small spelling correction: Γεια σου!")
            expect(page.get_by_role("button",name="Continue")).to_be_visible()
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#transcript")).to_contain_text("Πώς σε λένε;")
            answer("Με λένε Άννα")
            page.get_by_role("button",name="Continue").click()
            answer("Καλά")
            page.get_by_role("button",name="Continue").click()
            answer("Αντίο")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewTurns")).to_contain_text("Greeting recognized; spelling differs")
            expect(page.locator("#reviewStats")).to_contain_text("0 turns with unsupported responses")
            print("PASS transposed greeting spelling correction, progression and review")
        assert not external, external
        assert not errors, errors
        print("PASS extended scenario in both modes, reciprocal questions, eight-turn path and review")
        for mode in ["guided", "independent"]:
            page.get_by_role("button",name="Practice again").click()
            page.locator('input[value="body-and-movement"]').check()
            page.locator(f'input[value="{mode}"]').check()
            page.get_by_role("button",name="Start conversation").click()
            expect(page.locator("#scenarioTitle")).to_have_text("Body and movement")
            expect(page.locator("#progress")).to_have_text("Turn 1 of 12")
            expect(page.get_by_role("button",name="Listen to Greek: Γεια σου! Με τι βλέπεις;")).to_be_visible()
            for response in ["Βλέπω με τα μάτια μου. Εσύ;","Ακούω με τα αφτιά μου","Αναπνέω από τη μύτη","Στο στόμα","Τρώω ψωμί. Εσύ;","Πίνω νερό. Τι πίνεις;","Πέντε δάχτυλα","Περπατώ με τα πόδια μου","Τρέχω και περπατώ","Ο Ερμής τρέχει","Ακούμε μουσική","Αντίο"]:
                if response.startswith("Τρώω") and mode=="guided":
                    answer("Τρως ψωμί")
                    expect(page.locator("#feedback")).to_contain_text("Use τρώω")
                    expect(page.locator("#suggestion")).to_contain_text("Τρώω ψωμί.")
                    expect(page.locator("#suggestion")).to_contain_text("I eat bread.")
                    expect(page.locator("#suggestion .pronunciation-cue")).to_be_visible()
                    expect(page.locator("#suggestion .pronunciation-cue")).to_contain_text("TRO-o pso-MEE.")
                if response.startswith("Πίνω") and mode=="guided":
                    answer("Πίνεις νερό")
                    expect(page.locator("#feedback")).to_contain_text("Use πίνω")
                    expect(page.locator("#suggestion")).to_contain_text("Πίνω νερό.")
                    expect(page.locator("#suggestion")).to_contain_text("I drink water.")
                    expect(page.locator("#suggestion .pronunciation-cue")).to_be_visible()
                    expect(page.locator("#suggestion .pronunciation-cue")).to_contain_text("PEE-no neh-RO.")
                if response=="Ο Ερμής τρέχει" and mode=="guided":
                    answer("Ο Ερμής τρέχω")
                    expect(page.locator("#feedback")).to_contain_text("Use τρέχει")
                answer(response)
                if response.startswith("Τρώω"):
                    expect(page.locator("#transcript")).to_contain_text("Τρώω ψωμί.")
                if response.startswith("Πίνω"):
                    expect(page.locator("#transcript")).to_contain_text("Πίνω καφέ.")
                if response.startswith("Βλέπω"):
                    expect(page.locator("#transcript")).to_contain_text("Βλέπω με τα μάτια μου.")
                page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewStats")).to_contain_text("12 of 12 turns completed")
            if mode=="guided":
                expect(page.locator("#reviewTurns")).to_contain_text("Use τρέχει")
                expect(page.locator("#reviewTurns")).to_contain_text("Use τρώω")
                expect(page.locator("#reviewStats")).to_contain_text("3 assisted")
                expect(page.locator("#reviewTurns")).to_contain_text("Use πίνω")
            else:
                expect(page.locator("#reviewTurns")).not_to_contain_text("Not evaluated")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if not production:
            page.goto(base+"conversation/index.html")
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεαι σου!")
            expect(page.locator("#feedback")).to_contain_text("Small spelling correction: Γεια σου!")
            expect(page.get_by_role("button",name="Continue")).to_be_visible()
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#transcript")).to_contain_text("Πώς σε λένε;")
            answer("Με λένε Άννα")
            page.get_by_role("button",name="Continue").click()
            answer("Καλά")
            page.get_by_role("button",name="Continue").click()
            answer("Αντίο")
            page.get_by_role("button",name="Continue").click()
            expect(page.locator("#reviewTurns")).to_contain_text("Greeting recognized; spelling differs")
            expect(page.locator("#reviewStats")).to_contain_text("0 turns with unsupported responses")
            print("PASS transposed greeting spelling correction, progression and review")
        assert not external, external
        assert not errors, errors
        print("PASS body-and-movement scenario in both modes, verb agreement, alternate forms, pronunciation")
        # Only test discovery after the privacy checks above: existing staging app has its own consent system.
        page.goto(base+"index.html")
        if production:
            expect(page.locator(".release-version")).to_contain_text("v1.15.0")
            expect(page.get_by_role("button",name="Talk to Ermis",exact=True)).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.get_by_role("button",name="Talk to Ermis",exact=True).click()
            page.get_by_role("link",name="Start a conversation with Ermis").click()
            expect(page.get_by_role("heading",name="Talk to Ermis")).to_be_visible()
            expect(page.get_by_role("link",name="Back to Ermis",exact=True)).to_be_visible()
            expect(page.get_by_text("Conversation preview · No saved history")).to_be_visible()
            before=page.evaluate("JSON.stringify(localStorage)")
            page.get_by_role("button",name="Start conversation").click()
            answer("Γεια σου!")
            page.get_by_role("button",name="Continue").click()
            assert page.evaluate("JSON.stringify(localStorage)") == before
            page.get_by_role("link",name="Back to Ermis",exact=True).click()
            expect(page.get_by_role("button",name="Talk to Ermis",exact=True)).to_be_visible()
            print("PASS production discovery, return to root and no conversation storage writes")
        else:
            expect(page.locator("#hermesPrototype")).to_have_count(0)
            page.goto(base+"index.html?hermes=1")
            expect(page.locator("#hermesPrototype")).to_be_visible()
            page.locator("#hermesPrototype a").click()
            expect(page.get_by_role("heading",name="Talk to Ermis")).to_be_visible()
            print("PASS discovery default-off and explicit opt-in")
        browser.close()
finally:
    server.shutdown()
