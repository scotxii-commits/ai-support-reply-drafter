import unittest
from drafter import detect_intent, draft_reply


class TestDrafter(unittest.TestCase):
    def test_refund_intent(self):
        self.assertEqual(detect_intent("I was charged twice, please refund"), "refund")

    def test_login_draft(self):
        draft = draft_reply("I am locked out and cannot sign in", "Sara")
        self.assertEqual(draft.intent, "login")
        self.assertIn("Sara", draft.text)

    def test_frustrated_tone_adds_apology(self):
        draft = draft_reply("This is unacceptable and urgent, my package did not arrive")
        self.assertEqual(draft.tone, "frustrated")
        self.assertIn("sorry", draft.text.lower())

    def test_unknown_is_general(self):
        self.assertEqual(detect_intent("A synthetic question"), "general")

    def test_always_needs_human_review(self):
        self.assertTrue(draft_reply("Thank you, great service").needs_human_review)


if __name__ == "__main__":
    unittest.main()
