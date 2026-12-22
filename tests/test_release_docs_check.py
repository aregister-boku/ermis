import unittest
from release_docs_check import check, check_staging, check_production_bundle

class ReleaseDocsCheckTests(unittest.TestCase):
    def setUp(self):
        self.readme = "[Release register](docs/RELEASE_STATUS.md)"
        self.index = "[Release register](RELEASE_STATUS.md)"
        self.register = "| [Production](https://example.com) | v1.22.0 accepted |\n"
        self.html = '<span class="release-version">v1.22.0 · Independent curriculum</span>'

    def test_current(self):
        self.assertEqual(check(self.readme, self.index, self.register, self.html), [])

    def test_stale_register(self):
        self.assertTrue(check(self.readme, self.index, self.register.replace("v1.22.0", "v1.21.0"), self.html))

    def test_candidate(self):
        self.assertEqual(check(self.readme, self.index, self.register, self.html.replace("v1.22.0", "v1.23.0"), root_changed=True), [])

    def test_duplicate_readme(self):
        self.assertTrue(check(self.readme + "\n## Current release\nv1.20.0", self.index, self.register, self.html))

    def test_missing_index(self):
        self.assertTrue(check(self.readme, "", self.register, self.html))

    def test_missing_footer(self):
        self.assertTrue(check(self.readme, self.index, self.register, ""))

    def test_duplicate_production_rows(self):
        self.assertTrue(check(self.readme, self.index, self.register * 2, self.html))

class StagingReleaseLabelTests(unittest.TestCase):
    def setUp(self):
        self.register = "| [Independent staging](https://example.com/staging) | Staging 39 / v1.23.0-rc.39 candidate |"
        self.stage = 'STAGING · v1.23.0 release candidate 39 <span class="release-version">v1.23.0-rc.39 · Independent curriculum · Staging 39</span>'
        self.talk = '<header><a>Back</a><span>v1.23.0-rc.39 · Staging 39 · No saved history</span></header>'

    def test_aligned(self):
        self.assertEqual(check_staging(self.register, self.stage, self.talk), [])

    def test_stale_talk(self):
        self.assertTrue(check_staging(self.register, self.stage, self.talk.replace("rc.39", "rc.37").replace("Staging 39", "Staging 37")))

    def test_stale_banner(self):
        self.assertTrue(check_staging(self.register, self.stage.replace("release candidate 39", "release candidate 38"), self.talk))

    def test_stale_register(self):
        self.assertTrue(check_staging(self.register.replace("rc.39", "rc.38"), self.stage, self.talk))

class ProductionBundleLabelTests(unittest.TestCase):
    def setUp(self):
        self.html = '<span class="release-version">v1.23.0 · Independent curriculum</span>'
        self.stage = '<span class="release-version">v1.23.0-rc.39 · Staging 39 · Production baseline v1.23.0</span>'
        self.talk = '<header><a>Back</a><span>Conversation preview · v1.23.0 · No saved history</span></header>'

    def test_match(self):
        self.assertEqual(check_production_bundle(self.html, self.stage, self.talk), [])

    def test_stale_talk(self):
        self.assertTrue(check_production_bundle(self.html, self.stage, self.talk.replace("v1.23.0", "v1.22.0")))

    def test_stale_baseline(self):
        self.assertTrue(check_production_bundle(self.html, self.stage.replace("baseline v1.23.0", "baseline v1.22.0"), self.talk))

if __name__ == "__main__":
    unittest.main()
