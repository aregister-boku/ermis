import unittest
from pilot_access import matrix, check


class AccessMatrix(unittest.TestCase):
    def setUp(self):
        self.rows = [[*key, "matched" if key[1] == "class" and key[3] == "admitted" else "denied", "synthetic"] for key in matrix()]

    def test_complete(self):
        self.assertEqual(len(self.rows), 144)
        self.assertEqual(check(self.rows), [])

    def test_incomplete(self):
        self.assertTrue(check([]))
        self.assertTrue(check(self.rows[1:]))
        self.assertTrue(check(self.rows + self.rows[:1]))

    def test_every_result_is_required(self):
        for row in self.rows:
            old = row[4]
            row[4] = "denied" if old == "matched" else "matched"
            self.assertTrue(check(self.rows))
            row[4] = old

    def test_wrong_bundle_or_absent_evidence(self):
        for index in [0, 5]:
            row = self.rows[0].copy()
            row[index] = ""
            self.assertTrue(check([row, *self.rows[1:]]))


if __name__ == "__main__":
    unittest.main()
