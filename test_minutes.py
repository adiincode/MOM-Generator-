import unittest
from minutes import offline_minutes

SAMPLE = """Aditya: The login page crashes when a session expires.
Neha: We decided to postpone the demo until the fix passes testing.
Rahul: I will fix the login issue by Thursday.
Priya: I will test the fix by Friday noon.
Aditya: Who will inform the client?
Priya: Next meeting is Friday at 3 PM."""


class OfflineTest(unittest.TestCase):
    def test_sample(self):
        m = offline_minutes(SAMPLE)
        self.assertEqual(len(m["decisions"]), 1)
        self.assertEqual(m["actions"], [
            {"owner": "Rahul", "task": "Fix the login issue", "deadline": "Thursday"},
            {"owner": "Priya", "task": "Test the fix", "deadline": "Friday noon"},
        ])
        self.assertEqual(m["questions"], ["Who will inform the client?"])
        self.assertEqual(m["next_meeting"], "Friday at 3 PM")

    def test_missing_details(self):
        m = offline_minutes("I'll update the docs.")
        self.assertEqual(m["actions"][0]["owner"], "Unassigned")
        self.assertEqual(m["actions"][0]["deadline"], "Not specified")


if __name__ == "__main__":
    unittest.main()
