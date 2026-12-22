"""ERM-078: visible heritage badges and a one-time live award; synthetic state only."""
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
        context = browser.new_context(
            viewport={"width":360,"height":800} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900},
            reduced_motion="reduce")
        context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
        page = context.new_page()
        errors=[]
        page.on("pageerror", lambda e:errors.append(str(e)))
        page.on("dialog", lambda d:d.accept())
        page.goto(base)
        expect(page.locator(".release-version")).to_contain_text("v1.23.0" if PRODUCTION else "v1.23.0-rc.39")
        # No hidden disclosure or synthetic awards on first use.
        page.get_by_role("button", name="My Progress", exact=True).click()
        expect(page.get_by_role("heading", name="Section badges", exact=True)).to_be_visible()
        expect(page.locator("#badgeEarnedCount")).to_have_text("0 of 8 earned")
        expect(page.locator('.badge-intro')).to_contain_text('Unassisted answers in a separate revisit session count toward badges')
        expect(page.locator("#sectionAchievements article")).to_have_count(8)
        expect(page.locator("#sectionAchievements .earned")).to_have_count(0)
        expect(page.locator(".badge-celebration")).to_have_count(0)
        assert page.evaluate("""() => {
          const portraits=[...document.querySelectorAll('#sectionAchievements .badge-portrait')];
          return new Set(portraits.map(e=>getComputedStyle(e).backgroundPosition)).size===8 &&
            portraits.every(e=>getComputedStyle(e).backgroundImage.includes('greek-heritage.webp')) &&
            document.documentElement.scrollWidth<=innerWidth+1 &&
            document.querySelector('.badge-collection').getBoundingClientRect().top < document.querySelector('.mistake-panel').getBoundingClientRect().top;
        }""")
        asset = context.request.get(base+"badges/greek-heritage.webp")
        assert asset.ok and asset.body().startswith(b"RIFF") and asset.body()[8:12]==b"WEBP"
        assert page.locator("#sectionAchievements .badge-name").all_text_contents() == [
            "Hermes","Hestia","Saint Anna","Demeter","Saint Nicholas","Artemis","Athena","Saints Cyril & Methodius"]
        # Seed prior exact independent evidence on the smallest topic except one.
        target=page.evaluate("""() => {
          const q=seed.find(q=>q.topic==='daily' && !q.preview && hintCopy(q));
          const event=(item,i)=>({id:'badge-fixture-'+i,session:'badge-fixture-history',date:today(),time:today()+'T01:00:00Z',item:item.id,skill:item.skill,source:item.source,prompt:item.prompt,answer:item.answers[0],expected:item.answers.join(' | '),grade:'correct',originalGrade:'correct',help:'',phase:'independent',due:today(),seconds:1,overridden:false});
          S.events.push(...seed.filter(x=>x.topic===q.topic && !x.preview && x.id!==q.id).map(event));
          if(!save())throw Error('Synthetic history not saved');
          return q.id;
        }""")
        page.evaluate("renderDashboard()")
        expect(page.locator("#badgeEarnedCount")).to_have_text("0 of 8 earned")
        assert page.evaluate("sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key==='daily').count===sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key==='daily').total-1")
        # Hint does not earn the last item.
        def start(item, mode="topic-daily"):
            page.evaluate("""([item,mode])=>{show('practice');$('mode').value=mode;$('limit').value='5';start(true,[item]);}""",[item,mode])
            page.wait_for_function("!!session && !!current && !checked")
        def answer():
            page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
            page.locator("#submitAnswer").click()
            page.wait_for_function("checked")
        start(target)
        page.locator("#answerHint").click()
        answer()
        expect(page.locator(".badge-celebration")).to_have_count(0)
        assert not page.evaluate("badgeEarnedSnapshot().has('daily')")
        page.evaluate("finish(true)")
        # A separate same-day revisit is qualifying coverage but not an additional headline attempt.
        headline_before=page.evaluate("JSON.stringify(firstDailyRecall(dashboardEvidence().i))")
        start(target,"mistakes")
        assert page.evaluate("session.mode==='mistakes' && current.phase==='independent'")
        answer()
        assert page.evaluate("JSON.stringify(firstDailyRecall(dashboardEvidence().i))")==headline_before
        # Genuine unaided success celebrates exactly once, without moving focus to a dialog.
        award=page.locator(".badge-celebration[data-new-badge=daily]")
        expect(award).to_have_count(1)
        expect(award).to_contain_text("You earned Hermes")
        assert award.locator(".badge-portrait").evaluate("(el)=>getComputedStyle(el).animationName")=="none"
        expect(page.locator("#feedback button[data-practice-action=next]")).to_be_visible()
        assert page.evaluate("badgeEarnedSnapshot().has('daily')")
        # Refresh returns the existing checked answer, no re-award; badge state derives from history.
        page.reload()
        expect(page.locator(".badge-celebration")).to_have_count(0)
        page.evaluate("show('dashboard')")
        expect(page.locator("#badgeEarnedCount")).to_have_text("1 of 8 earned")
        expect(page.locator('[data-badge=daily]')).to_have_class("achievement earned")
        expect(page.locator('[data-badge=daily]')).to_contain_text("Section completed")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        if page.evaluate("!!session"):
            page.evaluate("finish(true)")
        start(target)
        answer()
        expect(page.locator(".badge-celebration")).to_have_count(0)
        page.evaluate("finish(true)")
        # Previously earned badge and synthetic pre-existing state do not replay a celebration.
        page.evaluate("show('dashboard')")
        expect(page.locator("#badgeEarnedCount")).to_have_text("1 of 8 earned")
        expect(page.locator(".badge-celebration")).to_have_count(0)
        # An active checkpoint must not leak a new completion before it is ended.
        second=page.evaluate("""() => {
          const q=seed.find(q=>q.topic==='home' && !q.preview);
          S.events.push(...seed.filter(x=>x.topic==='home'&&!x.preview&&x.id!==q.id).map((item,i)=>({id:'badge-checkpoint-fixture-'+i,session:'badge-checkpoint-history',date:today(),time:today()+'T01:00:00Z',item:item.id,skill:item.skill,source:item.source,prompt:item.prompt,answer:item.answers[0],expected:item.answers.join(' | '),grade:'correct',originalGrade:'correct',help:'',phase:'independent',due:today(),seconds:1,overridden:false})));
          if(!save())throw Error('Synthetic history not saved');return q.id;
        }""")
        start(second,"checkpoint")
        answer()
        expect(page.locator(".badge-celebration")).to_have_count(0)
        assert not page.evaluate("badgeEarnedSnapshot().has('home')")
        page.locator("#feedback button[data-practice-action=next]").click()
        expect(page.locator(".badge-celebration[data-new-badge=home]")).to_contain_text("You earned Hestia")
        page.evaluate("show('dashboard')")
        expect(page.locator("#badgeEarnedCount")).to_have_text("2 of 8 earned")
        assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).events.length===S.events.length && !Object.keys(JSON.parse(localStorage.getItem(KEY))).some(k=>/badge|award/i.test(k))")
        assert not errors, errors
        browser.close()
        print("PASS section badges: visible collection, eight portraits, reduced motion, exact unaided transition, hint exclusion, separate revisit coverage and unchanged headline, reload/repeat suppression, checkpoint deferral, responsive layout and existing storage only")
finally:
    server.shutdown()
