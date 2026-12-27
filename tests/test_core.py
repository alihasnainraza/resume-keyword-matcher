"""Tests for the resume keyword matcher core engine."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from resume_matcher import find_skills, frequent_keywords, match, tokenize  # noqa: E402


class TestTokenize(unittest.TestCase):
    def test_lowercases_and_strips_punctuation(self):
        self.assertEqual(
            tokenize("Python, SQL! Machine-learning."),
            ["python", "sql", "machine-learning"],
        )

    def test_empty_text(self):
        self.assertEqual(tokenize(""), [])


class TestFindSkills(unittest.TestCase):
    def test_finds_single_and_multiword_skills(self):
        skills = find_skills("I know Python and machine learning.")
        self.assertIn("python", skills)
        self.assertIn("machine learning", skills)

    def test_no_false_positive_inside_words(self):
        # "git" must not match inside "digital".
        self.assertNotIn("git", find_skills("digital marketing expert"))

    def test_special_characters(self):
        skills = find_skills("Experience with C++ and Node.js")
        self.assertIn("c++", skills)
        self.assertIn("node.js", skills)


class TestFrequentKeywords(unittest.TestCase):
    def test_repeated_meaningful_words_only(self):
        words = frequent_keywords(
            "Python developer. Python python. The and the and."
        )
        self.assertIn("python", words)
        self.assertNotIn("the", words)

    def test_single_occurrence_excluded(self):
        self.assertEqual(frequent_keywords("unique words only here"), [])


class TestMatch(unittest.TestCase):
    def test_perfect_match_scores_100(self):
        result = match(
            "Python developer with machine learning and Git.",
            "Need Python, machine learning and Git.",
        )
        self.assertEqual(result.score, 100.0)
        self.assertEqual(result.missing, ())
        self.assertEqual(result.verdict, "Strong match")

    def test_missing_keywords_reported(self):
        result = match(
            "Python developer.",
            "Need Python, Docker and Kubernetes.",
        )
        self.assertIn("python", result.matched)
        self.assertIn("docker", result.missing)
        self.assertIn("kubernetes", result.missing)
        self.assertLess(result.score, 50)

    def test_no_overlap_scores_zero(self):
        result = match("Chef with cooking experience.",
                       "Need Python and Docker.")
        self.assertEqual(result.score, 0.0)
        self.assertEqual(result.verdict, "Weak match")

    def test_empty_resume_raises(self):
        with self.assertRaises(ValueError):
            match("   ", "Need Python.")

    def test_empty_job_raises(self):
        with self.assertRaises(ValueError):
            match("Python developer.", "")

    def test_to_dict_shape(self):
        data = match("Python.", "Need Python and SQL.").to_dict()
        self.assertEqual(data["matched_keywords"], ["python"])
        self.assertIn("sql", data["missing_keywords"])
        self.assertIn("score", data)


if __name__ == "__main__":
    unittest.main()
