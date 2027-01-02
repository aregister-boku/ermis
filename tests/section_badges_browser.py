"""ERM-078: visible heritage badges and a one-time live award; synthetic state only."""
import functools, http.server, os, threading, json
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
        from profile_recovery_checks import check_profile_recovery
        check_profile_recovery(browser, origin, base)
        context = browser.new_context(
            viewport={"width":360,"height":800} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900},
            reduced_motion="reduce")
        context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
        page = context.new_page()
        errors=[]
        page.on("pageerror", lambda e:errors.append(str(e)))
        page.on("dialog", lambda d:d.accept())
        page.goto(base)
        expect(page.locator(".release-version")).to_contain_text("v1.26.6" if PRODUCTION else "v1.26.6-rc.66")
        expect(page.locator('link[rel="manifest"]')).to_have_attribute("href", "manifest.webmanifest")
        manifest = context.request.get(base + "manifest.webmanifest").json()
        assert manifest["scope"] == manifest["start_url"] == manifest["id"] == "./"
        if PRODUCTION:
            assert manifest["short_name"] == "Ermis" and "staging" not in manifest["name"].lower()
        assert manifest["display"] == "standalone"
        for size in (180, 192, 512):
            file = f"ermis-{size}.png"
            if size == 180:
                expect(page.locator('link[rel="apple-touch-icon"]')).to_have_attribute("href", file)
            else:
                assert any(i["src"] == file for i in manifest["icons"])
            assert page.evaluate("async file => {const i=new Image();i.src=file;await i.decode();return [i.naturalWidth,i.naturalHeight]}",file) == [size,size]
        page.locator("#iphoneTip").click()
        expect(page.locator("#iphoneHeading")).to_be_focused()
        expect(page.locator("#iphoneGuide")).to_contain_text("Back up before switching")
        page.get_by_role("button", name="Home", exact=True).click()
        if page.locator("#moreButton").count(): page.locator("#moreButton").click()
        page.get_by_role("button",name="Help",exact=True).click()
        expect(page.locator("#help h2").first).to_have_text("Help")
        expect(page.locator("#contentLicensing")).to_be_attached()
        assert page.evaluate("document.getElementById('keyboardGuideHeading').compareDocumentPosition(document.getElementById('contentLicensing')) & Node.DOCUMENT_POSITION_FOLLOWING")
        expect(page.locator("#help [data-ermis-analytics-choice]:visible")).to_have_count(1)
        expect(page.locator("#help [data-ermis-analytics-choice=yes]")).to_be_visible()
        expect(page.locator("#help [data-ermis-analytics-choice=no]")).to_be_hidden()
        page.get_by_role("button",name="Manage my data",exact=True).click()
        expect(page.locator("#backupHeading")).to_be_focused()
        expect(page.get_by_role("button",name="Download backup")).to_be_in_viewport()
        assert page.evaluate("document.querySelector('#dataPanel').compareDocumentPosition(document.getElementById('logTable')) & Node.DOCUMENT_POSITION_FOLLOWING")
        assert page.evaluate("document.activeElement!==document.getElementById('restore')")
        assert page.evaluate("document.querySelector('#log button[onclick*=exportCSV]').compareDocumentPosition(document.getElementById('restore')) & Node.DOCUMENT_POSITION_FOLLOWING")
        page.evaluate("""() => {
          const before=S.events;
          try {
            S.events=['correct','partial','incorrect'].map((grade,i)=>({grade,date:today(),id:'display-'+i,phase:'independent',answer:'test',prompt:'test',error:'',help:''}));
            renderLog();
          } finally {S.events=before;}
        }""")
        expect(page.locator("#logTable td:nth-child(4)")).to_have_text(["Not yet correct","Almost correct","Correct"])
        page.evaluate("renderLog()")
        if page.locator("#moreButton").count(): page.locator("#moreButton").click()
        page.get_by_role("button",name="Reference",exact=True).click()
        expect(page.locator("#referenceResults .ref-card").first).to_contain_text("Everyday communication")
        expect(page.locator("#referenceResults .ref-card h3").first).to_have_text("Γεια σου")
        expect(page.locator("#referenceResults .ref-card h3").nth(1)).to_have_text("Γεια σας")
        expect(page.locator("#hermes")).to_contain_text("Ermis accepts natural alternatives")
        assert page.evaluate("""() => {
          const order=Object.values(topicNames);
          const labels=sel=>Array.from(document.querySelectorAll(sel),e=>e.textContent.trim());
          const same=a=>JSON.stringify(a)===JSON.stringify(order);
          return same(labels('#mode option[value^="topic-"]'))&&same(labels('#learningTopics .chapter-card h3'))&&same(labels('#referenceTopic option').slice(1));
        }""")
        page.get_by_role('button',name='Lessons',exact=True).click()
        for word in ["Άννα","σπίτια","διαβάζω","Θα ήθελα έναν καφέ"]:
            assert page.locator('#learningTopics [role=button]').filter(has_text=word).count()>0,word
        assert page.evaluate(r"""() => {
          const walker=document.createTreeWalker(document.querySelector('#learningTopics'),NodeFilter.SHOW_TEXT);
          while(walker.nextNode())if(/\p{Script=Greek}/u.test(walker.currentNode.data)&&!walker.currentNode.parentElement.closest('.tr-word,.tr-phrase,.lesson-plain'))return false;
          return true;
        }""")
        # No hidden disclosure or synthetic awards on first use.
        page.get_by_role("button", name="Progress", exact=True).click()
        expect(page.get_by_role("heading", name="Section badges", exact=True)).to_be_visible()
        expect(page.locator("#badgeEarnedCount")).to_have_text("0 of 8 earned")
        expect(page.locator('.badge-intro')).to_have_text('Answer every core question in a section correctly without help to earn its badge.')
        page.get_by_role('button', name='How progress is measured', exact=True).click()
        expect(page.locator('#pilot').get_by_role('heading', name='Section badges', exact=True)).to_be_visible()
        expect(page.locator('#pilot')).to_contain_text('Separate revisit sessions count, even on the same day; immediate extra review does not.')
        expect(page.locator('#pilot')).to_contain_text('Badges show section completion, not mastery or retention.')
        expect(page.locator('#pilot')).to_contain_text('we count your first answer to each question each day. We skip immediate extra review.')
        page.get_by_role('button', name='← Back to My Progress', exact=True).click()
        expect(page.get_by_role('heading', name='Section badges', exact=True)).to_be_visible()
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
        expect(page.locator("#feedback h3").first).to_have_text("Correct with help")
        expect(page.locator("#feedback .streak-line")).to_contain_text("Hints count")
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
        with page.expect_download() as saved:
            page.locator(".badge-backup button").click()
        assert saved.value.suggested_filename == f"ermis-backup-{page.evaluate('today()')}.json"
        backup_data = json.loads(saved.value.path().read_bytes())
        assert backup_data["events"] == page.evaluate("S.events")
        assert "daily" in backup_data["earnedBadges"]
        assert page.evaluate("checked")
        print("PASS badge reminder exports saved answers and award")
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
        expect(page.locator(".badge-backup")).to_have_count(0)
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
        assert page.evaluate("JSON.stringify(JSON.parse(localStorage.getItem(KEY)).events)===JSON.stringify(S.events)")
        assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).earnedBadges")==["daily","home"]
        # Exercise actual badge navigation and normal grading, not forced question IDs.
        # People and relationships is a fresh 38-core-item topic; every set is five
        # or fewer distinct questions until overage is exhausted.
        page.evaluate("S.lastPracticeLimit=5;save();show('dashboard')")
        badge=page.locator('[data-badge=people]')
        button=badge.get_by_role('button',name='Practice remaining questions for People and relationships')
        total=page.evaluate("sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key==='people').total")
        seen=set()
        rounds=0
        while len(seen)<total:
            rounds+=1
            assert rounds<=total
            page.get_by_role('button',name="Progress",exact=True).click()
            expect(button).to_be_visible()
            button.click()
            page.wait_for_function("!!session && !!current && !checked")
            assert page.evaluate("session.mode==='topic-people' && session.target<=5")
            expect(page.locator("#quiz .pill").first).to_contain_text("Remaining only")
            assert page.evaluate("session.target")<=total-len(seen)
            if rounds==1:
                active=page.evaluate("session.id")
                page.locator('#answer').fill('synthetic draft')
                page.get_by_role('button',name="Progress",exact=True).click()
                page.locator('[data-badge=body] button[data-practice-badge]').click()
                expect(page.locator('#badgePracticeStatus')).to_contain_text('A practice session is active')
                assert page.evaluate("session.id")==active
                page.get_by_role('button',name='Practice',exact=True).click()
                expect(page.locator('#answer')).to_have_value('synthetic draft')
            while page.evaluate("!!session"):
                item=page.evaluate("current.q.id")
                assert item not in seen, ('covered item was repeated',item)
                seen.add(item)
                answer()
                if len(seen)==total:
                    expect(page.locator('.badge-celebration[data-new-badge=people]')).to_contain_text('You earned Saint Anna')
                else:
                    expect(page.locator('.badge-celebration')).to_have_count(0)
                page.locator('#feedback button[data-practice-action=next]').click()
                page.wait_for_function("!session || !checked")
            page.get_by_role('button',name="Progress",exact=True).click()
            assert page.evaluate("sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key==='people').count")==len(seen)
            if rounds==2:
                page.reload()
                page.get_by_role('button',name="Progress",exact=True).click()
                assert page.evaluate("sectionAchievements(seed,dashboardEvidence().i).find(x=>x.key==='people').count")==len(seen)
        expect(badge).to_contain_text('Section completed')
        expect(button).to_have_count(0)
        expect(page.locator('#badgeEarnedCount')).to_have_text('3 of 8 earned')
        print(f'PASS actual badge-focused practice UI: {total} distinct IDs, {rounds} sets, earned celebration, saved progress, protected active draft')
        # Both environments carry the complete course award and streaks.
        expect(page.locator('#sectionAchievements .badge-bio')).to_have_count(8)
        assert page.evaluate("""() => {
          const c={phase:'independent',grade:'correct',help:'hint',item:'a'};
          const events=[c,c,{...c,grade:'incorrect',phase:'reinforcement'},c];
          const streak=answerStreak(events);
          const bank=[{id:'a'},{id:'p',preview:true}];
          const grown=courseAchievement([...bank,{id:'b'}],events);
          return streak.current===3&&streak.best===3&&answerStreak([...events,{...c,grade:'partial'}]).current===0&&
            courseAchievement(bank,events).earned&&!grown.earned&&grown.count===1&&grown.remaining.join()==='b'&&
            !courseAchievement(bank,[{...c,phase:'reinforcement'}]).earned;
        }""")
        if not PRODUCTION:
            page.evaluate("show('home')")
            card=page.locator("#home .independent-topic")
            expect(card).to_be_visible()
            assert card.evaluate("""el=>{const style=getComputedStyle(el);
                return style.alignSelf==='start' && el.offsetHeight <=
                    el.querySelector('h3').offsetHeight + el.querySelector('button').offsetHeight +
                    parseFloat(style.paddingTop)+parseFloat(style.paddingBottom)+parseFloat(style.rowGap)+6}""")
        page.get_by_role('button',name='Lessons',exact=True).click()
        expect(page.locator('.lesson-guide')).to_have_count(8)
        if not PRODUCTION:
            import hashlib
            html=(ROOT/"staging/independent/index.html").read_bytes()
            start=html.index(b'<article id="studyGuides"')
            assert hashlib.sha256(html[start:html.index(b'</article>',start)+10]).hexdigest()=="6230c7c5124fb03935c97f927918cb3b14486c525100c3d5c67c5c085b149cd1"
            expect(page.locator("#studyGuides details[open],#learningTopics details[open],#learningTopics table")).to_have_count(0)
            expect(page.locator("#learningTopics article > button")).to_have_count(8)
            study=page.locator("#learningTopics article").filter(has_text="Study and work")
            study.locator("summary").click()
            expect(study.locator(".lesson-guide b")).to_have_text("Τι διαβάζεις τώρα;")
            study.locator("summary").click()
            assert sum(int(v.split()[0]) for v in page.locator("#learningTopics small").all_text_contents())==517
            size=page.viewport_size
            page.set_viewport_size({"width":390,"height":844})
            page.evaluate("document.fonts.ready")
            height=page.evaluate("document.documentElement.scrollHeight")
            print("Lessons height at 390px",height)
            assert height<=1772,height
            page.set_viewport_size(size)
            page.get_by_role("button",name="Search Reference").click()
            for query in ["του χεριού","Περίμενε λίγο"]:
                page.locator("#referenceQuery").fill(query)
                expect(page.locator("#referenceResults")).to_contain_text(query)
            page.locator("#referenceQuery").fill("")
            page.evaluate("show('lessons')")
            page.locator('#learningTopics article summary').first.click()
        if PRODUCTION:
            page.locator('.lesson-guide summary').first.click()
            expect(page.locator('.lesson-guide details p').first).to_be_visible()
        else:
            assert all(x not in page.locator("#lessons").text_content() for x in ["Try it","Show answer"])
            expect(page.locator(".lesson-guide details")).to_have_count(0)
            expect(page.locator(".lesson-guide > strong")).to_have_count(8)
            expect(page.locator(".lesson-guide > p")).to_have_count(16)
            expect(page.locator(".lesson-guide > p").first).to_be_visible()
        if PRODUCTION:
            page.get_by_text('Greetings and everyday expressions',exact=True).click()
            expect(page.locator('.greeting-table .tr-phrase')).to_have_count(6)
        if page.locator("#moreButton").count(): page.locator("#moreButton").click()
        page.get_by_role('button',name='Stories',exact=True).click()
        expect(page.locator('#storyChoice')).to_have_value("1")
        expect(page.locator('#storyChoice option')).to_have_text(["The lost key · Starter","Two friends at the café · Beginner","Hermes and Saint Basil · Challenge"])
        for k,answers in [('1',[1,0,2]),('2',[0,2,1])]:
            page.locator('#storyChoice').select_option(k)
            expect(page.locator('#storyKeyWords dt button')).to_have_count(5)
            page.locator('#storyNext').click()
            for scene in range(3):
                expect(page.locator('#storyGreek button').first).to_be_visible()
                expect(page.locator('#storyImage')).to_be_hidden()
                page.locator('#storyNext').click()
            for a in answers:
                page.locator('#storyOptions button').nth(a).click()
                page.locator('#storyNext').click()
            expect(page.locator('#storyResult')).to_have_text('3 of 3 correct')
        page.locator('#storyChoice').select_option('0')
        expect(page.locator('#storyKeyWords dt button')).to_have_count(14)
        page.get_by_role("button",name="Progress",exact=True).click()
        page.locator('[data-badge="food"] .badge-practice').click()
        page.wait_for_function("!!session && !!current && !startingPractice")
        heading=page.locator('#activeModeName')
        expect(heading).to_have_text("Practicing remaining · Food and drink (Demeter) · 52 left")
        answer()
        expect(heading).to_contain_text("51 left")
        page.locator('#feedback [data-practice-action=next]').click()
        page.locator('#answerHint').click()
        answer()
        expect(heading).to_contain_text("51 left")
        page.evaluate("finish(false)")
        # Keep the three earned awards on the original profile. Use a separate
        # browser profile for the hint-only learner below.
        page.reload()
        page.evaluate("show('dashboard')")
        expect(page.locator("#badgeEarnedCount")).to_have_text("3 of 8 earned")
        assert page.evaluate("['daily','home','people'].every(k=>S.earnedBadges.includes(k))")
        separate=browser.new_context(viewport=context.pages[0].viewport_size, reduced_motion="reduce")
        separate.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") and r.request.method in ("GET","HEAD") else r.abort())
        page=separate.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(base)
        page.evaluate("""() => {
          const q=seed.find(x=>x.id==='ind-noun-50-gr');
          S.events=seed.filter(x=>!x.preview&&x!==q).map((x,i)=>({id:'course-'+i,session:'course',date:today(),time:today()+'T00:00:00Z',item:x.id,skill:x.skill,source:x.source,prompt:x.prompt,answer:x.answers[0],expected:x.answers[0],grade:'correct',originalGrade:'correct',help:'hint',phase:'independent',due:today(),seconds:1,overridden:false}));
          if(!save())throw Error('save failed');
        }""")
        page.get_by_role('button',name="Progress",exact=True).click()
        expect(page.locator('#courseAward')).to_contain_text('516 of 517')
        page.get_by_role('button',name='Practice unfinished exercises').click()
        expect(page.locator("#quiz .pill").first).to_contain_text("Remaining only")
        page.locator('#answerHint').click()
        answer()
        expect(page.locator('[data-new-badge=course]')).to_contain_text('Alpha to Omega')
        expect(page.locator('#feedback .streak-line')).to_contain_text('517 correct in a row')
        page.locator('#feedback button[data-practice-action=next]').click()
        page.reload()
        page.get_by_role('button',name="Progress",exact=True).click()
        expect(page.locator('#courseAward')).to_contain_text('All exercises complete')
        expect(page.locator('#badgeEarnedCount')).to_have_text('0 of 8 earned')
        expect(page.locator("#courseAward")).to_contain_text("Alpha 517 = 0 independent + 517 with a hint")
        expect(page.locator('#progressStreak')).to_contain_text('517 correct in a row')
        expect(page.locator('.badge-celebration')).to_have_count(0)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        assert page.evaluate("JSON.parse(localStorage.getItem(KEY)).earnedBadges.includes('course')")
        page.evaluate("""() => {
          seed.push({...seed[0],id:'future-item'});
          renderDashboard();
        }""")
        expect(page.locator("#courseAward.earned")).to_contain_text("517 of 518")
        expect(page.get_by_role("button",name="Practice unfinished exercises")).to_be_visible()
        expect(page.locator(".badge-celebration")).to_have_count(0)
        print('PASS course award, streak, new content, lessons and stories')
        assert not errors, errors
        def check_reset_recovery():
            # Only synthetic isolated origins. Download the actual backup, reset, then restore it.
            import tempfile
            clean=browser.new_context(accept_downloads=True,viewport={"width":360,"height":800})
            clean.route("**/*",lambda route:route.continue_() if route.request.url.startswith(origin+"/") else route.abort())
            test=clean.new_page()
            test.on("dialog",lambda d:d.accept())
            test.goto(base)
            test.evaluate("""() => {
              localStorage.setItem("unrelated","keep");
              S.events=seed.map((q,i)=>({id:'reset-'+i,session:'trial',item:q.id,prompt:q.prompt,answer:q.answers[0],date:today(),time:today()+'T00:00:00Z',grade:'correct',help:'',phase:'independent',skill:q.skill}));
              S.realLife={hermes:true,recalled:phraseKeys,recognized:phraseKeys};
              save();
            }""")
            test.reload()
            test.locator('#tab-dashboard').click()
            expect(test.locator('#badgeEarnedCount')).to_have_text('8 of 8 earned')
            test.get_by_role("button",name="Manage my data").click()
            test.locator('#openReset').click()
            expect(test.locator('#eraseProgress')).to_be_disabled()
            test.locator('#freshStart').get_by_text('Cancel',exact=True).click()
            assert test.evaluate("S.events.length===517 && S.earnedBadges.length===9 && S.realLife.hermes")
            stale=clean.new_page()
            stale.goto(base)
            stale.get_by_role("button",name="Manage my data").click()
            stale.locator('#openReset').click()
            test.evaluate("S.weights.errors=39;save()")
            stale.wait_for_function("storageBlocked")
            stale.locator('#ackReset').check()
            stale.locator('#eraseProgress').click()
            expect(stale.locator('#resetMessage')).to_contain_text('paused')
            expect(stale.locator('#storageState')).to_have_text('Saving paused in this tab')
            assert test.evaluate("JSON.parse(localStorage.getItem(KEY)).events.length===517")
            stale.close()
            test.locator('#openReset').click()
            with tempfile.TemporaryDirectory() as folder:
                with test.expect_download() as dl:
                    test.get_by_role("button",name="Download a backup first").click()
                path=Path(folder)/dl.value.suggested_filename
                assert path.name == f"ermis-backup-{test.evaluate('today()')}.json"
                dl.value.save_as(path)
                # Separate cookie/storage jar, not a simulation of Safari eviction.
                other=browser.new_page(viewport={"width":360,"height":800})
                other.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin+"/") else r.abort())
                other.on("dialog",lambda d:d.accept())
                other.goto(base)
                assert other.evaluate("S.events.length===0")
                other.locator('#iphoneTip').click()
                other.locator('#iphoneGuide button').click()
                legacy_path=Path(folder)/"athena-backup-2026-12-27.json"
                legacy_path.write_bytes(path.read_bytes())
                for source in (legacy_path, path):
                    other.evaluate("document.getElementById('backupStatus').textContent=''")
                    other.locator('#restore').set_input_files(source)
                    expect(other.locator('#backupStatus')).to_contain_text('Backup merged and saved successfully')
                    other.reload()
                    assert other.evaluate("S.events.length===517 && S.earnedBadges.length===9 && S.realLife.hermes")
                    assert other.evaluate("S.events.map(e=>e.id).sort()") == test.evaluate("S.events.map(e=>e.id).sort()")
                    other.get_by_role("button",name="Manage my data").click()
                other.close()
                print("PASS Athena and Ermis filenames restored in isolated browser, 517 distinct answers and ten awards")
                test.locator('#ackReset').check()
                with test.expect_navigation():
                    test.locator('#eraseProgress').click()
                assert test.evaluate("S.events.length===0 && !S.earnedBadges?.length && !S.realLife?.hermes && localStorage.getItem('unrelated')==='keep'")
                test.get_by_role("button",name="Manage my data").click()
                test.locator('#restore').set_input_files(path)
                expect(test.locator('#backupStatus')).to_contain_text('Backup merged and saved successfully')
                test.reload()
                assert test.evaluate("S.events.length===517 && S.earnedBadges.length===9 && S.realLife.hermes")
            clean.close()
            print('PASS reset cancellation, stale tab protection, JSON download and recovery of 517 answers and ten awards')
        check_reset_recovery()
        browser.close()
        print("PASS section badges: visible collection, eight portraits, reduced motion, exact unaided transition, hint exclusion, separate revisit coverage and unchanged headline, reload/repeat suppression, checkpoint deferral, responsive layout and existing storage only")
finally:
    server.shutdown()

# Run the supplemental badge in a fresh browser on both deployment targets.
import runpy
runpy.run_path(str(ROOT / "tests" / "real_life_browser.py"))
