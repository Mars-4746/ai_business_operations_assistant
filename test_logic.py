import unittest

from logic import blockers, demo_analysis


class RuleTests(unittest.TestCase):
    def test_leaking_tap(self):
        r = demo_analysis("My tap is leaking. Come today? How much?", "")
        self.assertEqual((r["category"], r["urgency"]), ("Technical support", "High"))
        self.assertTrue(r["risk_flags"])

    def test_wrong_price_blocked(self):
        self.assertTrue(blockers("It costs R900.", "Inspection: R450"))

    def test_verified_price_allowed(self):
        self.assertEqual(blockers("It costs R450.", "Inspection: R450"), [])

    def test_guarantee_blocked(self):
        self.assertTrue(blockers("We guarantee it.", ""))


if __name__ == "__main__":
    unittest.main()
