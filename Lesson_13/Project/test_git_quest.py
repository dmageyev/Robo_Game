import unittest

from git_quest import is_correct_answer


class IsCorrectAnswerTests(unittest.TestCase):
    def test_returns_true_for_matching_option(self):
        self.assertTrue(is_correct_answer("2", 2))

    def test_returns_false_for_different_option(self):
        self.assertFalse(is_correct_answer("1", 2))

    def test_returns_false_for_non_numeric_answer(self):
        self.assertFalse(is_correct_answer("abc", 2))

    def test_returns_false_for_blank_answer(self):
        self.assertFalse(is_correct_answer("", 2))


if __name__ == "__main__":
    unittest.main()
