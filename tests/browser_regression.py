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


if __name__ == "__main__":
    unittest.main(verbosity=2)
