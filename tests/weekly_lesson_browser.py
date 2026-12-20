"""Fresh-profile weekly lesson regression; synthetic state only, no external traffic."""
import functools,http.server,os,subprocess,threading
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
PRODUCTION=os.getenv("ERMIS_PRODUCTION_CANDIDATE")=="1"
base=origin+("/" if PRODUCTION else "/staging/independent/")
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
        expect(page.locator(".release-version")).to_contain_text("v1.20.0" if PRODUCTION else "story, badges and feedback candidate")
        if not PRODUCTION:
            from greek_translation_checks import check_greek_translation
            check_greek_translation(page)
            page.reload()
        if True: # Shared staging and production story/navigation acceptance.
            # The primary toolbar must remain one row even when the viewport is narrow.
            assert page.evaluate("(() => {const n=document.querySelector('#nav'), b=[...n.querySelectorAll('button')];return b.length===8 && b.every(x=>Math.abs(x.getBoundingClientRect().top-b[0].getBoundingClientRect().top)<1 && getComputedStyle(x).whiteSpace==='nowrap') && getComputedStyle(n).flexWrap==='nowrap' && document.documentElement.scrollWidth<=innerWidth+1})()")
            page.get_by_role("button",name="Stories",exact=True).click()
            expect(page.locator("#storyCount")).to_have_text("Vocabulary")
            # Greek story headings use the same accessible hover/tap translation as dialogue.
            for key,translation in [("heading-title","Hermes and Saint Basil"),("heading-vocab","Key words")]:
                tip=page.locator("#story-tip-"+key)
                trigger=page.locator('button[aria-describedby="story-tip-'+key+'"]')
                expect(tip).to_be_hidden()
                trigger.hover()
                expect(tip).to_be_visible()
                expect(tip).to_have_text(translation)
                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()
                page.locator("#storyCount").hover()
                trigger.click()
                expect(tip).to_be_visible()
                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()
                page.locator("#storyCount").click()
            expect(page.locator("#storyKeyWords dt")).to_have_count(14)
            expect(page.locator("#storyKeyWords dt button")).to_have_count(14)
            expect(page.locator("#storyKeyWords dd").first).to_have_text("Merry Christmas!")
            vtrigger=page.locator("#storyKeyWords dt button").first
            vtip=page.locator("#story-tip-vocab-0")
            expect(vtip).to_be_hidden()
            vtrigger.hover()
            expect(vtip).to_be_visible()
            expect(vtip).to_have_text("Pronunciation (approx.): kah-LAH khree-STOO-yeh-nah")
            page.keyboard.press("Escape")
            expect(vtip).to_be_hidden()
            page.locator("#storyCount").hover()
            vtrigger.click()
            expect(vtip).to_be_visible()
            page.keyboard.press("Escape")
            expect(vtip).to_be_hidden()
            page.locator("#storyCount").click()

            expect(page.locator("#storyKeyWords")).to_contain_text("η ευτυχία")
            expect(page.locator("#storyImage")).to_be_hidden()
            expect(page.locator("#storyStepVocab")).to_have_attribute("aria-current","step")
            page.locator("#storyStepQuiz").click()
            expect(page.locator("#storyCount")).to_have_text("Question 1 of 10")
            expect(page.locator("#storyStepQuiz")).to_have_attribute("aria-current","step")
            page.locator('button[aria-describedby="story-tip-heading-quiz"]').click()
            expect(page.locator("#story-tip-heading-quiz")).to_be_visible()
            expect(page.locator("#story-tip-heading-quiz")).to_have_text("Comprehension questions")
            page.keyboard.press("Escape")
            expect(page.locator("#story-tip-heading-quiz")).to_be_hidden()
            page.locator("#storyStepVocab").click()
            expect(page.locator("#storyCount")).to_have_text("Vocabulary")
            expect(page.locator("#storyKeyWords dt")).to_have_count(14)
            page.locator("#storyStepRead").click()
            expect(page.locator("#storyStepRead")).to_have_attribute("aria-current","step")
            expect(page.locator("#storyCount")).to_have_text("1 of 4")
            expect(page.locator("#storyGreek")).to_contain_text("Καλά Χριστούγεννα")
            expect(page.locator("#storyGreek mark.story-keyword").first).to_have_text("Καλά Χριστούγεννα")
            page.get_by_text("Words to remember",exact=True).click()
            page.locator("#storyVocab button").first.click()
            expect(page.locator("#story-tip-recap-0-0")).to_have_text("Pronunciation (approx.): kah-LAH khree-STOO-yeh-nah")
            expect(page.locator("#story-tip-recap-0-0")).to_be_visible()
            page.keyboard.press("Escape")
            page.get_by_text("Words to remember",exact=True).click()

            expect(page.locator("#storyGreek .story-speaker-hermes")).to_have_count(2)
            expect(page.locator("#storyGreek .story-speaker-basil")).to_have_count(1)
            expect(page.locator(".story-speaker-hermes .story-speaker-label").first).to_have_text("Ερμής:")
            expect(page.locator(".story-speaker-basil .story-speaker-label")).to_have_text("Άγιος Βασίλης:")
            assert page.evaluate("getComputedStyle(document.querySelector('.story-speaker-hermes button')).color!==getComputedStyle(document.querySelector('.story-speaker-basil button')).color")
            page.wait_for_function("document.getElementById('storyImage').complete && document.getElementById('storyImage').naturalWidth>0")
            # Translations are hidden until requested; test hover, dismissal, touch-style activation and keyboard.
            line=page.locator("#storyGreek .story-translation").first
            trigger=line.locator("button")
            tip=line.locator("[role=tooltip]")
            expect(tip).to_be_hidden()
            trigger.hover()
            expect(tip).to_be_visible()
            expect(tip).to_contain_text("Merry Christmas")
            page.keyboard.press("Escape")
            expect(tip).to_be_hidden()
            page.locator("#storyCount").hover()
            trigger.click()
            expect(tip).to_be_visible()
            page.locator("#storyCount").click()
            expect(tip).to_be_hidden()
            trigger.focus()
            page.keyboard.press("Tab")
            expect(page.locator("#storyGreek .story-translation").nth(1).locator("[role=tooltip]")).to_be_visible()
            page.keyboard.press("Escape")
            expect(page.locator("#storyGreek .story-translation").nth(1).locator("[role=tooltip]")).to_be_hidden()
            for i in range(2,5):
                page.locator("#storyNext").click()
                expect(page.locator("#storyCount")).to_have_text(f"{i} of 4")
                assert page.locator("#storyGreek mark.story-keyword").count()>0
                if i==2:
                    page.locator("#storyStepVocab").click()
                    expect(page.locator("#storyCount")).to_have_text("Vocabulary")
                    page.locator("#storyStepRead").click()
                    expect(page.locator("#storyCount")).to_have_text("2 of 4")
            expect(page.locator("#storyGreek")).to_contain_text("υγεία, χαρά και ευτυχία")
            recap=page.locator("#storyVocab")
            if not recap.is_visible():
                page.get_by_text("Words to remember",exact=True).click()
            for item in recap.locator("button").all():
                page.locator("#storyCount").hover()
                item.click()
                pop=page.locator("#"+item.get_attribute("aria-describedby"))
                expect(pop).to_be_visible()
                bounds=pop.bounding_box()
                assert bounds["width"]>=150, bounds
                assert bounds["x"]>=0 and bounds["x"]+bounds["width"]<=page.evaluate("innerWidth"), bounds
                assert bounds["height"]<135, bounds
                page.keyboard.press("Escape")
                page.locator("#storyCount").hover()
                expect(pop).to_be_hidden()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            print("PASS fourth-panel short-word pronunciation tips fit viewport")
            page.locator("#storyNext").click()
            expect(page.locator("#storyCount")).to_have_text("Question 1 of 10")
            expect(page.locator("#storyNext")).to_be_disabled()
            qtip=page.locator("#storyQuestion [role=tooltip]")
            expect(qtip).to_be_hidden()
            page.locator("#storyQuestion .story-translation-trigger").click()
            expect(qtip).to_be_visible()
            expect(qtip).to_contain_text("What does Hermes")
            page.keyboard.press("Escape")
            expect(qtip).to_be_hidden()
            for i,choice in enumerate([1,1,2,1,0,0,0,0,1,0]):
                expect(page.locator("#storyCount")).to_have_text(f"Question {i+1} of 10")
                if i>=5:
                    expect(page.locator("#storyExerciseType")).to_contain_text("True or false?")
                    expect(page.locator("#storyOptions button")).to_have_text(["Σωστό","Λάθος"])
                else:
                    expect(page.locator("#storyExerciseType")).to_have_text("Multiple choice")
                page.locator("#storyOptions button").nth(choice).click()
                expect(page.locator("#storyFeedback")).to_contain_text("Not quite." if i in (0,6) else "Correct!")
                expect(page.locator("#storyOptions button").nth(choice)).to_be_disabled()
                if i==1:
                    page.locator("#storyStepVocab").click()
                    expect(page.locator("#storyCount")).to_have_text("Vocabulary")
                    page.locator("#storyStepQuiz").click()
                    expect(page.locator("#storyCount")).to_have_text("Question 2 of 10")
                    expect(page.locator("#storyFeedback")).to_contain_text("Correct!")
                    expect(page.locator("#storyOptions button").nth(choice)).to_be_disabled()
                    page.locator("#storyPrev").click()
                    expect(page.locator("#storyFeedback")).to_contain_text("Not quite.")
                    page.locator("#storyNext").click()
                    expect(page.locator("#storyFeedback")).to_contain_text("Correct!")
                page.locator("#storyNext").click()
            expect(page.locator("#storyResult")).to_have_text("8 of 10 correct")
            page.locator('button[aria-describedby="story-tip-heading-done"]').click()
            expect(page.locator("#story-tip-heading-done")).to_be_visible()
            expect(page.locator("#story-tip-heading-done")).to_have_text("Well done!")
            page.keyboard.press("Escape")
            expect(page.locator("#story-tip-heading-done")).to_be_hidden()
            page.locator("#storyStepVocab").click()
            expect(page.locator("#storyCount")).to_have_text("Vocabulary")
            page.locator("#storyStepQuiz").click()
            expect(page.locator("#storyResult")).to_have_text("8 of 10 correct")
            page.locator("#storyNext").click()
            expect(page.locator("#storyCount")).to_have_text("Vocabulary")
            assert page.evaluate("storyAnswers.length===0")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            page.get_by_role("button",name="Talk to Ermis",exact=True).click()
            expect(page.get_by_role("link",name="Start a conversation with Ermis")).to_have_attribute("href","conversation/index.html?release=1.20.0" if PRODUCTION else "conversation/index.html")
            page.get_by_role("button",name="My Progress",exact=True).click()
            page.get_by_text("Section badges",exact=True).click()
            expect(page.locator("#sectionAchievements article")).to_have_count(8)
            expect(page.locator("#sectionAchievements .earned")).to_have_count(0)
            assert page.evaluate("S.events.length===0")
            print("PASS story browsing, on-demand translations, Hermes tab, empty badge state and no new attempts")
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
        # Check rendered metric cards with a controlled local-only history.
        page.evaluate("""() => {
            session=null;current=null;delete S.activePractice;
            const a='ind-noun-36-gr', b='ind-noun-37-gr';
            const event=(id,item,ago,grade='correct',phase='independent',help='')=>({
                id,item,session:'metric-fixture',date:addDays(today(),-ago),time:addDays(today(),-ago)+'T12:00:00Z',grade,phase,help,gap:99,unseen:true,due:today(),skill:'Vocabulary'
            });
            S.events=[event('metric-1',a,14),event('metric-2',a,7),event('metric-3',a,0),event('metric-4',b,6),event('metric-5',b,0,'incorrect'),event('metric-6',b,-1),event('metric-7','retired-id',3)];
            S.sessions=[];show('dashboard');
        }""")
        def metric_card(label):
            return page.locator('#metrics .metric').filter(has=page.locator('.eyebrow',has_text=label))
        expect(metric_card('7+ day retention')).to_contain_text('2 / 2 eligible checks')
        expect(metric_card('Recalled items this week')).to_contain_text('1 / 1')
        expect(metric_card('Core mastery')).to_contain_text('1 / 517')
        expect(metric_card('Archived curriculum attempts')).to_contain_text('1')
        expect(metric_card('Excluded history')).to_contain_text('1 invalid/future date')
        expect(page.locator('#progressSummary')).to_contain_text('2 / 2 eligible checks')
        assert not errors,errors
        if PRODUCTION:
            # Upgrade and rollback an actual preceding root on the same isolated local origin.
            # Source is the previously accepted v1.18.1 commit, not a handwritten backup.
            prior=subprocess.check_output(["git","show","2a75b05489f743518ebbfb8f2037e27466e9002a:index.html"],cwd=ROOT)
            assert b"v1.18.1" in prior
            migration=browser.new_context(viewport={"width":390,"height":844} if os.getenv("ERMIS_MOBILE")=="1" else {"width":1440,"height":900})
            previous_url=origin+"/prior-production.html"
            def route_previous(route):
                if route.request.url==previous_url:
                    route.fulfill(status=200,content_type="text/html; charset=utf-8",body=prior)
                elif route.request.url.startswith(origin+"/") and route.request.method in ("GET","HEAD"):
                    route.continue_()
                else:
                    route.abort()
            migration.route("**/*",route_previous)
            old=migration.new_page()
            old_errors=[]
            old.on("pageerror",lambda e:old_errors.append(str(e)))
            old.on("dialog",lambda d:d.accept())
            old.goto(previous_url)
            expect(old.locator(".release-version")).to_contain_text("v1.18.1")
            old.evaluate("ermisAnalytics.choose(false)")
            assert old.evaluate("ermisAnalytics.read()==='no'")
            old.get_by_role("button",name="Practice",exact=True).click()
            old.locator("#mode").select_option("topic-body")
            old.locator("#limit").select_option("5")
            old.locator("#sessionStart").click()
            old.wait_for_function("!!session && !!current && !startingPractice")
            old.locator("#answer").fill(old.evaluate("current.q.answers[0]"))
            old.locator("#submitAnswer").click()
            old.wait_for_function("checked")
            old.locator('#feedback [data-practice-action="next"]').click()
            old.locator("#answer").fill("retained synthetic v1.18.1 draft")
            old.wait_for_function("JSON.parse(localStorage.getItem(KEY)).activePractice.draft==='retained synthetic v1.18.1 draft'")
            baseline=old.evaluate("({events:structuredClone(S.events),session:session.id,item:current.q.id,key:KEY,queue:session.queue.map(x=>x.q.id)})")
            old.goto(base)
            expect(old.locator(".release-version")).to_contain_text("v1.20.0")
            assert old.evaluate("ermisAnalytics.read()==='no'")
            expect(old.locator("#ermisAnalyticsNotice")).to_be_hidden()
            old.wait_for_function("!!session && !!current")
            old.get_by_role("button",name="Practice",exact=True).click()
            expect(old.locator("#answer")).to_have_value("retained synthetic v1.18.1 draft")
            assert old.evaluate("({events:structuredClone(S.events),session:session.id,item:current.q.id,key:KEY,queue:session.queue.map(x=>x.q.id)})")==baseline
            old.locator("#answer").fill(old.evaluate("current.q.answers[0]"))
            old.locator("#submitAnswer").click()
            old.wait_for_function("checked")
            old.locator('#feedback [data-practice-action="next"]').click()
            old.locator("#answer").fill("retained synthetic v1.20.0 draft")
            old.wait_for_function("JSON.parse(localStorage.getItem(KEY)).activePractice.draft==='retained synthetic v1.20.0 draft'")
            updated=old.evaluate("({events:structuredClone(S.events),session:session.id,item:current.q.id,key:KEY,queue:session.queue.map(x=>x.q.id)})")
            assert len(updated["events"])==len(baseline["events"])+1 and updated["events"][:-1]==baseline["events"]
            assert updated["events"][-1]["applicationVersion"]=="1.20.0"
            old.goto(previous_url)
            old.wait_for_function("!!session && !!current")
            old.get_by_role("button",name="Practice",exact=True).click()
            expect(old.locator("#answer")).to_have_value("retained synthetic v1.20.0 draft")
            assert old.evaluate("({events:structuredClone(S.events),session:session.id,item:current.q.id,key:KEY,queue:session.queue.map(x=>x.q.id)})")==updated
            assert not old_errors,old_errors
            migration.close()
            print("PASS same-origin v1.18.1 to v1.20.0 upgrade and rollback with original/added history and typed draft")
        browser.close()
        print("PASS fresh weekly topic selection, empty state, scoped practice/reinforcement, refresh recovery, saved lesson workflow")
finally:
    server.shutdown()

import sys
subprocess.check_call([sys.executable,str(ROOT/'tests'/'reference_browser.py')])

subprocess.check_call(['node',str(ROOT/'tests'/'mistake_patterns_logic.cjs')])
subprocess.check_call([sys.executable,str(ROOT/'tests'/'mistake_patterns_browser.py')])

subprocess.check_call([sys.executable,str(ROOT/'tests'/'first_use_browser.py')])

subprocess.check_call([sys.executable,str(ROOT/'tests'/'hint_trust_browser.py')])

subprocess.check_call([sys.executable,str(ROOT/'tests'/'consent_banner_browser.py')])

subprocess.check_call(['node',str(ROOT/'tests'/'optional_subject_pronoun.cjs')],cwd=ROOT)
subprocess.check_call([sys.executable,str(ROOT/'tests'/'optional_subject_pronoun_browser.py')])
