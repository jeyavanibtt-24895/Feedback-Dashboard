import unittest

import pandas as pd

from privacy import REDACTION_MARKER, redact_feedback_text


class RedactFeedbackTextTests(unittest.TestCase):
    def test_replaces_email_and_keeps_the_rest_of_the_comment(self):
        data = pd.DataFrame({
            "comment": ["The examples helped; email me at student@example.test."],
        })

        safe = redact_feedback_text(data)
        result = safe.loc[0, "comment"]

        self.assertNotIn("student@example.test", result)
        self.assertIn(REDACTION_MARKER, result)
        self.assertIn("The examples helped", result)

    def test_replaces_multiple_emails(self):
        data = pd.DataFrame({
            "comment": ["a@example.test and b@example.org"],
        })

        result = redact_feedback_text(data).loc[0, "comment"]

        self.assertNotIn("a@example.test", result)
        self.assertNotIn("b@example.org", result)
        self.assertEqual(result.count(REDACTION_MARKER), 2)

    def test_keeps_comment_without_email_unchanged(self):
        comment = "The examples were helpful."
        data = pd.DataFrame({"comment": [comment]})

        self.assertEqual(redact_feedback_text(data).loc[0, "comment"], comment)

    def test_redacts_all_learner_written_fields_without_mutating_input(self):
        data = pd.DataFrame({
            "comment": ["Write to student@example.test"],
            "difficult": ["Email student@example.test"],
            "useful": ["Useful topic"],
            "idea": ["Contact student@example.test"],
            "helped_most": ["More examples"],
        })

        safe = redact_feedback_text(data)

        self.assertIn("student@example.test", data.loc[0, "comment"])
        self.assertNotIn("student@example.test", " ".join(safe.iloc[0].dropna()))
        self.assertEqual(safe.loc[0, "useful"], "Useful topic")


if __name__ == "__main__":
    unittest.main()
