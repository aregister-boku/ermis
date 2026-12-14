"""Ermis browser regression tests. All learner data is synthetic and local.
Run: pip install playwright; python -m playwright install chromium; python tests/browser_regression.py
Optional: ERMIS_BROWSER=webkit ERMIS_MOBILE=1 python tests/browser_regression.py
"""
import functools
import http.server
import json
import os
from pathlib import Path
import threading
import unittest
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
KEY = "athena-class-v1"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Regression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(QuietHandler, directory=str(ROOT))
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}/"
        cls.pw = sync_playwright().start()
        cls.browser = getattr(cls.pw, os.environ.get("ERMIS_BROWSER", "chromium")).launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        viewport = {"width": 390, "height": 844} if os.environ.get("ERMIS_MOBILE") == "1" else {"width": 1440, "height": 900}
        self.context = self.browser.new_context(viewport=viewport, accept_downloads=True)
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.page.goto(self.url)
        self.page.wait_for_function("typeof S !== 'undefined' && typeof current !== 'undefined'")

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.errors, [], "Uncaught browser errors")

    def state(self):
        return self.page.evaluate("JSON.parse(localStorage.getItem(" + json.dumps(KEY) + "))")

    def ids(self):
        return [event["id"] for event in self.state()["events"]]

    def start(self, mode="adaptive", length=5):
        self.page.locator("#tab-practice").click()
        if self.page.locator("#changeSetup").is_visible():
            self.page.locator("#changeSetup").click()
        self.page.locator("#mode").select_option(mode)
        self.page.locator("#limit").select_option(str(length))
        self.page.locator("#sessionStart").click()
        self.page.wait_for_function("!startingPractice && !!session && !!current")
        self.assertEqual(self.page.evaluate("session.mode"), mode)

    def grade(self, answer=None, enter=False):
        before = len(self.ids())
        if answer is None:
            answer = self.page.evaluate("current.q.answers[0]")
        self.page.locator("#answer").fill(answer)
        if enter:
            self.page.locator("#answer").press("Enter")
        else:
            self.page.locator("#submitAnswer").click()
        self.page.wait_for_function("checked")
        self.assertEqual(len(self.ids()), before + 1)
        self.assertEqual(len(set(self.ids())), len(self.ids()))

    def advance(self):
        self.page.locator("#feedback [data-practice-action=next]").click()

    def reload_practice(self):
        self.page.reload()
        self.page.locator("#tab-practice").click()

    def import_bytes(self, content):
        self.page.locator("#restore").set_input_files(
            {"name": "synthetic-backup.json", "mimeType": "application/json", "buffer": content}
        )
        self.page.wait_for_function("document.getElementById('restore').value === ''")

    def test_004_016_navigation_and_resume(self):
        self.start()
        for i in range(3):
            self.grade(enter=i == 1)
            self.advance()
        ids = self.ids()
        self.page.locator("#answer").fill("synthetic draft")
        self.page.locator("#answerForm [data-practice-action=previous]").click()
        expect(self.page.locator("#previousAnswerDialog")).to_be_visible()
        self.page.locator("#olderAnswer").click()
        self.page.locator("#olderAnswer").click()
        self.page.locator("#newerAnswer").click()
        self.page.locator("#newerAnswer").click()
        self.page.locator("#newerAnswer").click()
        expect(self.page.locator("#previousAnswerDialog")).not_to_be_visible()
        expect(self.page.locator("#answer")).to_have_value("synthetic draft")
        self.assertEqual(self.ids(), ids)
        self.reload_practice()
        expect(self.page.locator("#answer")).to_have_value("synthetic draft")
        self.grade()
        graded = self.ids()
        self.reload_practice()
        expect(self.page.locator("#feedback [data-practice-action=next]")).to_be_visible()
        self.assertEqual(self.ids(), graded)
        self.advance()
        self.assertEqual(self.ids(), graded)

    def test_004_completed_session_and_backup(self):
        self.start(length=20)
        for _ in range(20):
            self.grade()
            self.advance()
        expect(self.page.locator("#completionTitle")).to_be_visible()
        original = self.state()
        self.assertEqual(len(original["events"]), 20)
        self.assertEqual(len(original["sessions"]), 1)
        self.page.reload()
        self.assertEqual(self.ids(), [e["id"] for e in original["events"]])
        self.assertEqual(self.state()["sessions"], original["sessions"])
        self.page.evaluate("show('log')")
        with self.page.expect_download() as download:
            self.page.get_by_role("button", name="Download backup").click()
        backup = Path(download.value.path()).read_bytes()
        for _ in range(2):
            self.import_bytes(backup)
            expect(self.page.locator("#backupStatus")).to_contain_text("successfully")
            self.assertEqual(self.ids(), [e["id"] for e in original["events"]])
        self.import_bytes(b'{"version": 1, "events": "bad"}')
        expect(self.page.locator("#backupStatus")).to_contain_text("Invalid backup")
        self.assertEqual(self.ids(), [e["id"] for e in original["events"]])
        self.page.reload()
        self.assertEqual(self.ids(), [e["id"] for e in original["events"]])

    def test_004_profiles_and_blocked_storage(self):
        self.start()
        self.grade()
        original = self.ids()
        with self.browser.new_context() as separate:
            other = separate.new_page()
            other.goto(self.url)
            expect(other.locator("#storageState")).to_contain_text("0 answers")
        self.assertEqual(self.ids(), original)
        self.context.add_init_script("""
            const write = Storage.prototype.setItem;
            Storage.prototype.setItem = function(key, value) {
                if (key === 'athena-class-v1') throw new DOMException('Test quota failure', 'QuotaExceededError');
                return write.call(this, key, value);
            };
        """)
        self.reload_practice()
        self.advance()
        self.page.locator("#answer").fill(self.page.evaluate("current.q.answers[0]"))
        self.page.locator("#submitAnswer").click()
        expect(self.page.locator("#storageState")).to_contain_text("Not saved")
        self.assertEqual(self.ids(), original)
        self.assertTrue(self.page.evaluate("S.events.length > JSON.parse(localStorage.getItem(KEY)).events.length"))

    def test_016_lengths_and_lesson_scope(self):
        for length in (5, 10, 20):
            self.start(length=length)
            items = self.page.evaluate("[current,...session.queue].map(x=>({id:x.q.id,preview:!!x.q.preview,prompt:promptKey(x.q)}))")
            self.assertEqual(len(items), length)
            self.assertFalse(any(x["preview"] for x in items))
            self.assertEqual(len({x["prompt"] for x in items}), length)
        for mode in ("textbook7", "textbook7-vocab", "textbook7-nouns", "textbook7-colors", "textbook7-verbs", "textbook7-communication"):
            self.start(mode, 5)
            self.assertTrue(self.page.evaluate("[current,...session.queue].every(x=>/(?:^|;\\s*)Lesson 7\\b/u.test(x.q.source)&&!x.q.preview&&textbookMatch(x.q,session.mode))"))

    def test_analytics_staging_lifecycle_and_question_limits(self):
        # Local staging app only. Intercept every analytics request; never send synthetic learner events.
        captured=[]
        attempts=[]
        cors={"access-control-allow-origin":"*","access-control-allow-headers":"content-type","access-control-allow-methods":"POST, OPTIONS"}
        def ingest(route):
            if route.request.method=="OPTIONS":
                route.fulfill(status=204,headers=cors)
                return
            body=route.request.post_data_json
            attempts.append(body)
            if len(attempts)==1:
                route.fulfill(status=503,headers=cors,body="retry")
            else:
                captured.append(body)
                route.fulfill(status=200,headers=cors,content_type="application/json",body='{"status":1}')
        self.context.route("https://us.i.posthog.com/**",ingest)
        self.page.goto(self.url+"staging/")
        self.state=lambda: self.page.evaluate("JSON.parse(localStorage.getItem('ermis-staging-class-v1'))")
        self.page.wait_for_function("typeof ermisAnalytics !== 'undefined'")
        self.assertEqual(len(attempts),0)
        self.page.locator("#ermisAnalyticsNotice [data-ermis-analytics-choice=yes]").click()
        self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        self.assertGreaterEqual(len(attempts),2)
        self.assertEqual(attempts[0]["uuid"],attempts[1]["uuid"])
        self.assertEqual(attempts[0]["timestamp"],attempts[1]["timestamp"])
        for length in (5,10,20):
            self.start(length=length)
            before=len(self.ids())
            for i in range(length):
                if i==0:
                    self.page.locator("#answerHint").click()
                    self.grade()
                elif i==1:
                    self.grade("synthetic incorrect answer")
                else:
                    self.grade()
                self.assertEqual(self.page.evaluate("session.max"),length)
                self.advance()
            expect(self.page.locator("#completionTitle")).to_contain_text("Review complete")
            self.assertEqual(len(self.ids())-before,length)
            self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        complete=[x for x in captured if x["event"]=="practice_completed"]
        self.assertEqual([x["properties"]["answered"] for x in complete],[5,10,20])
        self.assertFalse(any("synthetic incorrect answer" in json.dumps(x) for x in captured))
        self.start(length=5)
        self.grade()
        self.page.evaluate("finish()")
        self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        self.assertEqual(captured[-1]["event"],"practice_ended_early")
        self.page.evaluate("ermisAnalytics.choose(false)")
        self.assertEqual(self.page.evaluate("ermisAnalytics.pendingCount()"),0)

    def test_analytics_production_lifecycle_and_question_limits(self):
        # Local production candidate only. Intercept every analytics request; never send synthetic learner events.
        captured=[]
        attempts=[]
        cors={"access-control-allow-origin":"*","access-control-allow-headers":"content-type","access-control-allow-methods":"POST, OPTIONS"}
        def ingest(route):
            if route.request.method=="OPTIONS":
                route.fulfill(status=204,headers=cors)
                return
            body=route.request.post_data_json
            attempts.append(body)
            if len(attempts)==1:
                route.fulfill(status=503,headers=cors,body="retry")
            else:
                captured.append(body)
                route.fulfill(status=200,headers=cors,content_type="application/json",body='{"status":1}')
        self.context.route("https://us.i.posthog.com/**",ingest)
        self.page.evaluate("localStorage.setItem('ermis-analytics-staging-consent-v1','yes')")
        self.page.reload()
        self.page.wait_for_function("typeof ermisAnalytics !== 'undefined'")
        self.assertEqual(len(attempts),0)
        self.page.locator("#ermisAnalyticsNotice [data-ermis-analytics-choice=yes]").click()
        self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        self.assertGreaterEqual(len(attempts),2)
        self.assertEqual(attempts[0]["uuid"],attempts[1]["uuid"])
        self.assertEqual(attempts[0]["timestamp"],attempts[1]["timestamp"])
        for length in (5,10,20):
            self.start(length=length)
            before=len(self.ids())
            for i in range(length):
                if i==0:
                    self.page.locator("#answerHint").click()
                    self.grade()
                elif i==1:
                    self.grade("synthetic incorrect answer")
                else:
                    self.grade()
                self.assertEqual(self.page.evaluate("session.max"),length)
                self.advance()
            expect(self.page.locator("#completionTitle")).to_contain_text("Review complete")
            self.assertEqual(len(self.ids())-before,length)
            self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        complete=[x for x in captured if x["event"]=="practice_completed"]
        self.assertEqual([x["properties"]["answered"] for x in complete],[5,10,20])
        self.assertTrue(all(x["properties"]["environment"]=="production" and x["properties"]["app_version"]=="1.11.9" for x in captured))
        self.assertFalse(any("synthetic incorrect answer" in json.dumps(x) for x in captured))
        self.start(length=5)
        self.grade()
        self.page.evaluate("finish()")
        self.page.wait_for_function("ermisAnalytics.pendingCount()===0")
        self.assertEqual(captured[-1]["event"],"practice_ended_early")
        self.page.evaluate("ermisAnalytics.choose(false)")
        self.assertEqual(self.page.evaluate("ermisAnalytics.pendingCount()"),0)

    def test_016_checkpoint_privacy(self):
        self.start("checkpoint", 5)
        expect(self.page.locator("#answerHint")).to_have_count(0)
        expect(self.page.locator("#answerReveal")).to_have_count(0)
        for _ in range(5):
            self.grade("synthetic wrong answer")
            expect(self.page.locator("#feedback")).to_contain_text("Feedback after assessment")
            expect(self.page.locator("#feedback .answer-comparison")).to_have_count(0)
            expect(self.page.locator("#feedback .tr-word")).to_have_count(0)
            self.advance()
        expect(self.page.locator("#completionTitle")).to_contain_text("Assessment complete")
        self.assertEqual(len(self.ids()), 5)

    def test_016_assisted_grading(self):
        self.start()
        self.page.locator("#answerHint").click()
        self.grade()
        self.assertEqual(self.state()["events"][-1]["help"], "hint")
        self.advance()
        self.page.locator("#answerReveal").click()
        self.page.wait_for_function("checked")
        event = self.state()["events"][-1]
        self.assertEqual(event["help"], "reveal")
        self.assertEqual(event["grade"], "incorrect")
        self.assertEqual(len(self.ids()), 2)

    def test_040_rotation_and_reload(self):
        previous = []
        for index in range(8):
            if index == 4:
                self.page.reload()
            self.start(length=20)
            items = self.page.evaluate("[current,...session.queue].map(x=>[x.q.id,promptKey(x.q)])")
            ids, prompts = {x[0] for x in items}, {x[1] for x in items}
            self.assertEqual(len(ids), 20)
            self.assertEqual(len(prompts), 20)
            for old_ids, old_prompts in previous[-6:]:
                self.assertTrue(ids.isdisjoint(old_ids), "Recent item repeated despite a large eligible pool")
                self.assertTrue(prompts.isdisjoint(old_prompts), "Recent prompt repeated despite a large eligible pool")
            previous.append((ids, prompts))
            self.assertLessEqual(len(self.state()["recentQuestionSets"]), 6)


    def test_004_notes_cycle_and_fresh_profile_restore(self):
        self.start()
        for _ in range(5):
            self.grade()
            self.advance()
        self.page.evaluate("""() => {
            S.lessons.push({id:'synthetic-lesson',date:'2026-12-01',title:'Synthetic class',
                topics:'Synthetic topics',changes:'',review:'',privateNote:'PRIVATE_TEST_SENTINEL',
                skills:['Vocabulary']});
            setCycleStart('2026-12-01');
        }""")
        original = self.state()
        self.assertEqual(original["cycleStart"], "2026-12-01")
        self.assertEqual(len(original["sessions"]), 1)
        self.assertEqual(self.page.evaluate("publicLesson(S.lessons[0]).privateNote === undefined"), True)
        self.assertNotIn("PRIVATE_TEST_SENTINEL", self.page.evaluate("lessonCard(S.lessons[0],null,true)"))
        self.page.evaluate("show('log')")
        with self.page.expect_download() as d:
            self.page.get_by_role("button", name="Download backup").click()
        backup = Path(d.value.path()).read_bytes()
        self.page.close()
        self.page = self.context.new_page()
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.goto(self.url)
        for field in ("events","sessions","lessons","cycleStart"):
            self.assertEqual(self.state()[field], original[field])
        with self.browser.new_context(accept_downloads=True) as profile:
            other = profile.new_page()
            other.on("dialog", lambda dialog: dialog.accept())
            other.goto(self.url)
            other.evaluate("show('log')")
            other.locator("#restore").set_input_files({"name":"synthetic.json","mimeType":"application/json","buffer":backup})
            expect(other.locator("#backupStatus")).to_contain_text("successfully")
            other.reload()
            restored = other.evaluate("JSON.parse(localStorage.getItem(KEY))")
            for field in ("events","sessions","lessons","cycleStart"):
                self.assertEqual(restored[field], original[field])

    def test_004_corrupt_storage_and_export_after_failed_write(self):
        self.start()
        self.grade()
        original = self.state()
        self.context.add_init_script("""
            const write = Storage.prototype.setItem;
            Storage.prototype.setItem = function(key,value) {
                if(key === 'athena-class-v1') throw new DOMException('test quota','QuotaExceededError');
                return write.call(this,key,value);
            };
        """)
        self.reload_practice()
        self.advance()
        self.page.locator("#answer").fill(self.page.evaluate("current.q.answers[0]"))
        self.page.locator("#submitAnswer").click()
        expect(self.page.locator("#storageState")).to_contain_text("Not saved")
        self.assertEqual(self.state(), original)
        self.page.evaluate("show('log')")
        with self.page.expect_download() as d:
            self.page.get_by_role("button", name="Download backup").click()
        recovered = json.loads(Path(d.value.path()).read_bytes())
        self.assertEqual(len(recovered["events"]), len(original["events"])+1)
        self.assertEqual(recovered["events"][:-1], original["events"])
        with self.browser.new_context() as bad:
            p = bad.new_page()
            p.add_init_script("""if(!localStorage.getItem('athena-class-v1'))localStorage.setItem('athena-class-v1','{invalid');""")
            p.goto(self.url)
            expect(p.locator("#storageState")).to_contain_text("Not saved")
            self.assertEqual(p.evaluate("localStorage.getItem(KEY)"), "{invalid")

    def test_004_mixed_scope_saved_session_recovery(self):
        self.start("textbook7", 5)
        self.grade()
        self.advance()
        self.page.locator("#answer").fill("synthetic unsaved answer")
        original = self.ids()
        self.page.evaluate("""() => {
            const a=JSON.parse(localStorage.getItem(KEY));
            a.activePractice.current.item=S.bank.find(q=>!q.preview&&!textbookMatch(q,'textbook7')).id;
            localStorage.setItem(KEY,JSON.stringify(a));
        }""")
        self.page.reload()
        expect(self.page.locator("#homeResumeNotice")).to_contain_text("Recorded answers are kept")
        expect(self.page.locator("#homeResumeNotice")).to_contain_text("unsubmitted answer")
        self.assertEqual(self.ids(), original)
        self.start("textbook7", 5)
        self.assertTrue(self.page.evaluate("[current,...session.queue].every(x=>textbookMatch(x.q,'textbook7'))"))

    def test_016_override_audit_and_checkpoint_guard(self):
        self.start("checkpoint",5)
        self.grade("synthetic wrong answer")
        eid=self.ids()[-1]
        self.page.evaluate("""eid=>{
            const previous=window.prompt;
            try {window.prompt=()=>{throw Error('Checkpoint override requested a prompt')};override(eid)}
            finally {window.prompt=previous}
        }""",eid)
        self.assertEqual(self.state()["events"][-1]["grade"],"incorrect")
        self.advance()
        for _ in range(4):
            self.grade("synthetic wrong answer")
            self.advance()
        expect(self.page.locator("#completionTitle")).to_contain_text("Assessment complete")
        expect(self.page.locator("#quiz table").first).to_contain_text(self.state()["events"][0]["expected"])
        self.page.evaluate("""eid=>{
            let inputs=['correct','']; const previous=window.prompt;
            try {window.prompt=()=>inputs.shift();override(eid)}finally{window.prompt=previous}
        }""",eid)
        self.assertEqual(self.state()["events"][0]["grade"],"incorrect")
        self.page.evaluate("""eid=>{
            let inputs=['correct','Synthetic grading audit'];const previous=window.prompt;
            try{window.prompt=()=>inputs.shift();override(eid)}finally{window.prompt=previous}
        }""",eid)
        event=self.state()["events"][0]
        self.assertEqual(event["grade"],"correct")
        self.assertEqual(event["originalGrade"],"incorrect")
        self.assertEqual(event["overrideReason"],"Synthetic grading audit")
        self.assertTrue(event["overridden"])
        self.page.reload()
        self.assertEqual(self.state()["events"][0],event)

    def test_016_duplicate_submission_and_navigation_guard(self):
        self.start()
        self.page.evaluate("""() => {
            const b=document.createElement('button');b.dataset.practiceAction='next';
            document.getElementById('quiz').append(b);b.click();b.remove()
        }""")
        expect(self.page.locator("#answerStatus")).to_contain_text("Check your answer")
        self.grade()
        ids=self.ids()
        self.page.evaluate("submitCurrentAnswer();submitCurrentAnswer();grade()")
        self.assertEqual(self.ids(),ids)
        self.advance()
        self.page.locator("#answer").fill("draft during review")
        self.page.locator("#answerForm [data-practice-action=previous]").click()
        expect(self.page.locator("#previousAnswerDialog")).to_be_visible()
        self.reload_practice()
        expect(self.page.locator("#answer")).to_have_value("draft during review")
        self.assertEqual(self.ids(),ids)

    def test_040_completed_sessions_due_review_and_small_pool(self):
        skills=set()
        for i in range(8):
            self.start(length=5)
            for _ in range(5):
                skills.add(self.page.evaluate("current.q.skill"))
                self.grade()
                self.advance()
            if i==3:self.page.reload()
        self.assertGreaterEqual(len(skills),3)
        self.assertEqual(len(self.ids()),40)
        self.assertEqual(len(self.state()["sessions"]),8)
        self.page.evaluate("""() => {
            const e=S.events[0];e.due='2000-01-01';e.grade='incorrect';
            for(const x of S.events.slice(1))x.due='2099-01-01';
            save()
        }""")
        before=self.state()["events"]
        self.start("review",5)
        self.assertTrue(self.page.evaluate("[current,...session.queue].every(x=>eligibleForMode(x.q,'review'))"))
        self.assertEqual(self.page.evaluate("session.target"),1)
        self.grade()
        self.advance()
        self.assertEqual(self.state()["events"][:-1],before)
        self.page.evaluate("S.events[0].grade='incorrect';S.events[1].grade='incorrect';save()")
        before=self.state()["events"]
        self.start("mistakes",5)
        self.assertTrue(self.page.evaluate("[current,...session.queue].every(x=>eligibleForMode(x.q,'mistakes'))"))
        self.assertEqual(self.state()["events"],before)

    def test_040_same_concept_reinforcement_end_to_end(self):
        self.start(length=5)
        self.page.evaluate("""() => {
            const q=S.bank.find(q=>q.id==='n01');
            S.recentQuestionSets=[];S.questionExposure={};previousQuestionSet=new Set([q.id]);
            current={q,phase:'independent'};
            session.queue=S.bank.filter(x=>!x.preview&&x.skill!==q.skill).slice(0,4).map(q=>({q,phase:'independent'}));
            renderQuestion();persistPractice();
        }""")
        self.grade("synthetic wrong answer")
        self.assertEqual(self.page.evaluate("session.queue[0].phase"),"reinforcement")
        self.assertTrue(self.page.evaluate("session.queue[0].q.id!==current.q.id&&conceptKey(session.queue[0].q)===conceptKey(current.q)"))
        prior=self.state()["events"]
        self.reload_practice()
        self.advance()
        self.assertEqual(self.page.evaluate("current.phase"),"reinforcement")
        self.grade()
        self.assertEqual(self.state()["events"][:-1],prior)
        self.assertEqual(self.state()["events"][-1]["phase"],"reinforcement")


    def test_004_actual_v172_same_origin_upgrade(self):
        # The original application is retrieved verbatim from immutable Git history.
        import subprocess
        legacy = subprocess.check_output(["git", "show",
            "6029332e453296bd4be46a89960cdf170f40dee4:index.html"], cwd=ROOT)
        self.assertIn(b"v1.7.2", legacy)
        with self.browser.new_context(accept_downloads=True) as profile:
            page=profile.new_page()
            page.on("dialog", lambda d: d.accept())
            page.route(self.url, lambda route: route.fulfill(status=200, content_type="text/html; charset=utf-8", body=legacy))
            page.goto(self.url)
            page.locator("#tab-practice").click()
            page.locator("#mode").select_option("adaptive")
            page.locator("#limit").select_option("5")
            page.locator("#sessionStart").click()
            page.wait_for_function("!startingPractice && !!session && !!current")
            for _ in range(5):
                page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
                page.locator("#submitAnswer").click()
                page.wait_for_function("checked")
                page.locator("#feedback button").last.click()
            expect(page.locator("#quiz")).to_contain_text("Session completed")
            page.evaluate("""() => {
                S.lessons.push({id:'legacy-note',date:'2026-12-01',title:'Synthetic legacy class',
                    topics:'Synthetic notes',changes:'',review:'',privateNote:'LEGACY_PRIVATE_TEST',skills:['Vocabulary']});
                setCycleStart('2026-12-01');
            }""")
            old=page.evaluate("JSON.parse(localStorage.getItem(KEY))")
            self.assertEqual(len(old["events"]),5)
            self.assertEqual(len(old["sessions"]),1)
            self.assertEqual(old["cycleStart"],"2026-12-01")
            page.unroute(self.url)
            page.reload()
            expect(page.locator("#storageState")).to_contain_text("5 answers")
            new=page.evaluate("JSON.parse(localStorage.getItem(KEY))")
            for field in ("events","sessions","lessons","cycleStart"):
                self.assertEqual(new[field],old[field],f"Migration changed {field}")
            self.assertTrue(page.evaluate("S.events.every(e=>S.bank.some(q=>q.id===e.item))"))
            page.locator("#tab-practice").click()
            page.locator("#mode").select_option("adaptive")
            page.locator("#limit").select_option("5")
            page.locator("#sessionStart").click()
            page.wait_for_function("!startingPractice && !!session && !!current")
            page.locator("#answer").fill(page.evaluate("current.q.answers[0]"))
            page.locator("#submitAnswer").click()
            page.wait_for_function("checked")
            after=page.evaluate("JSON.parse(localStorage.getItem(KEY))")
            self.assertEqual(after["events"][:-1],old["events"])
            self.assertEqual(len(after["events"]),6)

    def test_004_concurrent_tab_conflict_and_recovery(self):
        self.start()
        self.grade()
        other=self.context.new_page()
        other.goto(self.url)
        other.locator("#tab-practice").click()
        expect(other.locator("#storageState")).to_contain_text("1 answer")
        self.advance()
        self.grade()
        original=self.state()
        expect(other.locator("#storageNotice")).to_contain_text("another tab")
        self.assertFalse(other.evaluate("save()"))
        self.assertEqual(self.state(),original)
        other.reload()
        expect(other.locator("#storageState")).to_contain_text("2 answers")
        self.assertEqual(other.evaluate("JSON.parse(localStorage.getItem(KEY)).events"),original["events"])
        other.close()

    def test_040_seeded_full_rotation_matrix_and_scoped_reinforcement(self):
        self.start(length=5)
        for _ in range(5):
            self.grade()
            self.advance()
        prior=self.state()["events"]
        for mode,length,count in (("adaptive",20,12),("textbook7",20,8),("adaptive",5,12),("adaptive",10,12)):
            for i in range(count):
                if i in (0,6):self.page.reload()
                expected=self.page.evaluate("""([mode,length])=>{
                    const avoid=new Set([...previousQuestionSet,...(recentSets().at(-1)?.ids||[]),
                      ...(session?[current,...session.queue].filter(Boolean).map(x=>x.q.id):[])]);
                    const {tier}=rotationContext(avoid);
                    const pool=S.bank.filter(q=>eligibleForMode(q,mode));
                    return {fresh:Math.min(length,new Set(pool.filter(q=>tier(q)===0).map(promptKey)).size),
                        freshIds:pool.filter(q=>tier(q)===0).map(q=>q.id)}
                }""",[mode,length])
                self.start(mode,length)
                items=self.page.evaluate("[current,...session.queue].map(x=>[x.q.id,promptKey(x.q),eligibleForMode(x.q,session.mode)])")
                self.assertEqual(len(items),length)
                self.assertEqual(len({x[1] for x in items}),length)
                self.assertTrue(all(x[2] for x in items))
                fresh=set(expected["freshIds"])
                self.assertEqual(sum(x[0] in fresh for x in items),expected["fresh"])
                self.assertEqual(self.state()["events"],prior)
        self.start("textbook7",5)
        self.page.evaluate("""() => {
            S.recentQuestionSets=[];S.questionExposure={};previousQuestionSet=new Set();
            const pool=S.bank.filter(q=>textbookMatch(q,'textbook7'));
            const q=pool.find(a=>conceptKey(a)&&pool.some(b=>b.id!==a.id&&conceptKey(b)===conceptKey(a)&&promptKey(b)!==promptKey(a)));
            if(!q)throw Error('No scoped reinforcement fixture');
            current={q,phase:'independent'};
            session.queue=pool.filter(b=>b.id!==q.id&&conceptKey(b)!==conceptKey(q)).slice(0,4).map(q=>({q,phase:'independent'}));
            renderQuestion();persistPractice();
        }""")
        self.grade("synthetic wrong answer")
        self.assertTrue(self.page.evaluate("session.queue[0].phase==='reinforcement'&&textbookMatch(session.queue[0].q,session.mode)&&conceptKey(session.queue[0].q)===conceptKey(current.q)&&session.queue[0].q.id!==current.q.id"))
        self.reload_practice()
        self.advance()
        self.assertEqual(self.page.evaluate("current.phase"),"reinforcement")
        self.grade()
        self.assertEqual(self.state()["events"][:len(prior)],prior)



    def test_016_bank_feedback_rendering_matrix(self):
        # Exercise every built-in question with actual feedback rendering, without
        # adding fictitious attempts to the application's history.
        self.start()
        before=self.state()["events"]
        result=self.page.evaluate("""() => {
            const node=document.createElement('div');node.id='qa-feedback';document.body.append(node);
            const baseline=JSON.stringify(seed);const issues=[],counts={correct:0,partial:0,incorrect:0,reveal:0};
            let structured=0,verbs=0,nouns=0,meaning=0;
            const fail=(q,path,reason)=>issues.push({id:q.id,path,reason});
            try{
              for(const q of seed){
                if(teachingExplanations[q.id])structured++;
                if(isConjugation(q))verbs++;
                if(nounEndingPattern(q))nouns++;
                if(answerTranslations[q.id])meaning++;
                const options=[['correct',q.answers[0],''],['incorrect','SYNTHETIC_WRONG',''],['reveal','(not recalled)','reveal']];
                const partial=q.answers.map(a=>unaccent(a)).find(a=>classify(q,a)[0]==='partial');
                if(partial)options.push(['partial',partial,'']);
                for(const [path,answer,help] of options){
                  counts[path]++;
                  const [grade,error]=help==='reveal'?['incorrect',q.error]:classify(q,answer);
                  const e={id:'qa-render',item:q.id,answer,grade,help,error};
                  try{
                    feedback(e,q,false,node.id,true);
                    if(!node.querySelector('.answer-comparison'))fail(q,path,'missing comparison');
                    if(!node.querySelector('h4')||!teachingFeedback(q,e).trim())fail(q,path,'missing explanation');
                    const expected=path==='correct'?'Correct':path==='partial'?'Almost correct':path==='reveal'?'Not recalled':'Incorrect';
                    if(node.querySelector('h3')?.textContent.trim()!==expected)fail(q,path,'wrong heading');
                    if(path!=='correct'&&!node.querySelector('.answer-comparison')?.textContent.includes(q.answers[0]))fail(q,path,'accepted answer not displayed');
                    if(answerTranslations[q.id]&&!node.querySelector('.english-feedback'))fail(q,path,'missing mapped meaning');
                    if(isConjugation(q)&&path!=='correct'){
                      const rows=[...node.querySelectorAll('.verb-full-reference tbody tr')];
                      if(rows.length!==6||rows.filter(r=>r.classList.contains('required-person')).length!==1)fail(q,path,'incomplete six-person reference');
                      else for(let i=0;i<6;i++){
                        const form=seed.find(x=>isConjugation(x)&&x.lemma===q.lemma&&x.person===i);
                        if(!form||!rows[i].textContent.includes(form.answers[0]))fail(q,path,'reference differs from accepted form');
                      }
                    }
                    if(nounEndingPattern(q)&&path!=='correct'){
                      const required=node.querySelectorAll('.noun-pattern-reference tr.required-person');
                      if(required.length!==1||!required[0].textContent.includes(q.answers[0]))fail(q,path,'missing or incorrect highlighted noun pattern');
                    }
                    const steps=[...node.querySelectorAll('.teaching-steps li')].map(x=>x.textContent.trim());
                    if(new Set(steps).size!==steps.length)fail(q,path,'duplicate teaching steps');
                  }catch(e){fail(q,path,String(e))}
                }
              }
            }finally{node.remove()}
            return {items:seed.length,counts,structured,verbs,nouns,meaning,issues,unchanged:baseline===JSON.stringify(seed)};
        }""")
        print("FEEDBACK MATRIX "+json.dumps({k:v for k,v in result.items() if k!="issues"}),flush=True)
        print("FEEDBACK FINDINGS "+json.dumps(result["issues"][:40],ensure_ascii=False),flush=True)
        self.assertEqual(result["items"],853)
        self.assertTrue(result["unchanged"])
        self.assertEqual(self.state()["events"],before)
        self.assertEqual(result["issues"],[])

    def test_016_checkpoint_constructive_feedback(self):
        # Select deterministic examples from the existing bank. No answers or rules are altered.
        self.start("checkpoint",5)
        selected=self.page.evaluate("""() => {
          const questions=[
            seed.find(q=>q.id==='n01'),
            seed.find(q=>!q.preview&&q.skill==='Feminine genitive'&&nounEndingPattern(q)),
            seed.find(q=>!q.preview&&isConjugation(q)),
            seed.find(q=>!q.preview&&q.skill==='Articles & gender'&&teachingExplanations[q.id]),
            seed.find(q=>!q.preview&&q.skill==='Adjective forms'&&teachingExplanations[q.id])||
              seed.find(q=>!q.preview&&/adjective/i.test(q.skill)&&teachingExplanations[q.id])
          ];
          if(questions.some(q=>!q))throw Error('Missing representative grammar fixture');
          current={q:questions[0],phase:'checkpoint'};
          session.queue=questions.slice(1).map(q=>({q,phase:'checkpoint'}));
          renderQuestion();persistPractice();
          return questions.map(q=>({id:q.id,skill:q.skill,answer:q.answers[0]}));
        }""")
        for i,q in enumerate(selected):
            answer=q["answer"] if i==3 else ("βιβλία" if i==0 else "SYNTHETIC_WRONG")
            self.grade(answer)
            expect(self.page.locator("#feedback")).to_contain_text("Feedback after assessment")
            expect(self.page.locator("#feedback .english-feedback, #feedback .teaching-steps, #feedback .verb-full-reference")).to_have_count(0)
            self.advance()
        expect(self.page.locator("#completionTitle")).to_contain_text("Assessment complete")
        expect(self.page.locator("#quiz .verb-full-reference:not(.noun-pattern-reference) tbody tr")).to_have_count(6)
        self.assertGreaterEqual(self.page.locator("#quiz .noun-pattern-reference").count(),2)
        self.assertEqual(len(self.ids()),5)
        # The acceptance criterion also requires a constructive explanation at completion.
        # Report missing structured teaching steps independently of the reference tables.
        findings=self.page.evaluate("""() => S.events.filter(e=>e.grade!=='correct').map(e=>{
          const q=seed.find(q=>q.id===e.item),d=teachingExplanations[q.id];
          if(!d)return null;
          const steps=d.steps.map(([label,body])=>body).filter(Boolean);
          const text=document.getElementById('quiz').textContent;
          return {id:q.id,skill:q.skill,available:steps.length,shown:steps.filter(x=>text.includes(x)).length};
        }).filter(Boolean)""")
        print("CHECKPOINT EXPLANATION COVERAGE "+json.dumps(findings,ensure_ascii=False),flush=True)
        self.assertTrue(all(x["shown"]>0 for x in findings),"Missing constructive teaching steps in checkpoint completion: "+json.dumps(findings,ensure_ascii=False))
        explanations=self.page.locator("#quiz .checkpoint-explanation")
        expect(explanations).to_have_count(5)
        for i,q in enumerate(selected):
            card=explanations.nth(i)
            expect(card).to_have_attribute("data-question-id",q["id"])
            self.assertEqual(card.evaluate("(el)=>el.open"),i!=3)
            if i!=3:
                expect(card.locator(".teaching-steps")).to_be_visible()
        explanations.nth(3).locator("summary").click()
        expect(explanations.nth(3).locator(".teaching-steps")).to_be_visible()
        self.assertEqual(len(self.ids()),5)

    def test_016_incomplete_checkpoint_hides_explanations(self):
        self.start("checkpoint",5)
        self.grade("synthetic wrong answer")
        self.page.evaluate("finish()")
        expect(self.page.locator("#completionTitle")).to_contain_text("Assessment incomplete")
        expect(self.page.locator("#quiz .checkpoint-explanation, #quiz .teaching-steps, #quiz .verb-full-reference, #quiz .noun-pattern-reference")).to_have_count(0)
        self.assertEqual(len(self.ids()),1)




if __name__ == "__main__":
    unittest.main(verbosity=2)
