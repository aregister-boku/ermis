import unittest
from release_docs_check import check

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

if __name__ == "__main__":
    unittest.main()
