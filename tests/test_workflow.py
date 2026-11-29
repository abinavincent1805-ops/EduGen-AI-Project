
import unittest
from unittest.mock import patch

from workflow import run_edugen


class TestEduGenWorkflow(unittest.TestCase):

    @patch("workflow.edugen_workflow.invoke")
    def test_valid_input(self, mock_invoke):
        mock_invoke.return_value = {"status": "Completed"}

        result = run_edugen(
            "Computer Science", "Python", "Beginner", 45
        )

        self.assertEqual(result["status"], "Completed")
        mock_invoke.assert_called_once()

    def test_empty_subject(self):
        with self.assertRaisesRegex(ValueError, "valid subject"):
            run_edugen("", "Python", "Beginner", 45)

    def test_whitespace_subject(self):
        with self.assertRaisesRegex(ValueError, "valid subject"):
            run_edugen("   ", "Python", "Beginner", 45)

    def test_empty_topic(self):
        with self.assertRaisesRegex(ValueError, "valid topic"):
            run_edugen("Computer Science", "", "Beginner", 45)

    def test_whitespace_topic(self):
        with self.assertRaisesRegex(ValueError, "valid topic"):
            run_edugen("Computer Science", "   ", "Beginner", 45)

    def test_invalid_level(self):
        with self.assertRaisesRegex(ValueError, "Student level"):
            run_edugen("Computer Science", "Python", "Expert", 45)

    def test_lowercase_level(self):
        with self.assertRaisesRegex(ValueError, "Student level"):
            run_edugen("Computer Science", "Python", "beginner", 45)

    def test_duration_below_minimum(self):
        with self.assertRaisesRegex(ValueError, "between 10 and 180"):
            run_edugen("Computer Science", "Python", "Beginner", 5)

    def test_duration_above_maximum(self):
        with self.assertRaisesRegex(ValueError, "between 10 and 180"):
            run_edugen("Computer Science", "Python", "Beginner", 200)

    def test_decimal_duration(self):
        with self.assertRaisesRegex(ValueError, "whole number"):
            run_edugen("Computer Science", "Python", "Beginner", 45.5)

    def test_boolean_duration(self):
        with self.assertRaisesRegex(ValueError, "whole number"):
            run_edugen("Computer Science", "Python", "Beginner", True)

    def test_minimum_valid_duration(self):
        with patch("workflow.edugen_workflow.invoke") as mock_invoke:
            mock_invoke.return_value = {"status": "Completed"}

            result = run_edugen(
                "Computer Science", "Python", "Beginner", 10
            )

            self.assertEqual(result["status"], "Completed")

    def test_maximum_valid_duration(self):
        with patch("workflow.edugen_workflow.invoke") as mock_invoke:
            mock_invoke.return_value = {"status": "Completed"}

            result = run_edugen(
                "Computer Science", "Python", "Beginner", 180
            )

            self.assertEqual(result["status"], "Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
