"""Run representative original exercises without renaming archive files."""
from pathlib import Path
import runpy
import subprocess
import sys
import typing
import unittest

ROOT = Path(__file__).resolve().parent


def run_script(name, stdin):
    result = subprocess.run([sys.executable, str(ROOT / name)], input=stdin,
                            capture_output=True, text=True, timeout=5, check=True)
    return result.stdout.strip()


def solution(name, **judge_imports):
    # Only the explicitly selected, repository-owned solution files are executed.
    namespace = runpy.run_path(str(ROOT / name), init_globals=judge_imports)
    return namespace["Solution"]()


class RepresentativeExercises(unittest.TestCase):
    def test_greeting(self):
        self.assertTrue(run_script("Hello.py", "Ada\n").endswith(
            "Hello Ada Welcome to Python!"))

    def test_parity(self):
        for number, expected in [(0, "Even"), (8, "Even"), (-3, "Odd"), (7, "Odd")]:
            with self.subTest(number=number):
                self.assertEqual(run_script("Even or Odd", f"{number}\n"), expected)

    def test_prime(self):
        for number, expected in [(-1, False), (0, False), (1, False),
                                 (2, True), (13, True), (21, False)]:
            with self.subTest(number=number):
                self.assertTrue(run_script("Prime Number Checker", f"{number}\n").endswith(
                    "Prime Number" if expected else "Not a Prime Number"))
                if expected:
                    self.assertNotIn("Not a Prime Number", run_script(
                        "Prime Number Checker", f"{number}\n"))

    def test_lowercase_vowels(self):
        for phrase, expected in [("", "0"), ("rhythm", "0"), ("aeiou", "5"),
                                 ("hello world", "3")]:
            with self.subTest(phrase=phrase):
                self.assertEqual(run_script("Count Vowels", phrase + "\n"), expected)

    def test_reverse_words_judge_class(self):
        obj = solution("Reverse Words in a String")
        self.assertEqual(obj.reverseWords("  the sky  is blue "), "blue is sky the")
        self.assertEqual(obj.reverseWords("one"), "one")

    def test_majority_element_judge_class(self):
        obj = solution("Majority Element")
        # The original exercise assumes a strict majority exists.
        self.assertEqual(obj.majorityElement([3]), 3)
        self.assertEqual(obj.majorityElement([2, 2, 1, 1, 1, 2, 2]), 2)
        self.assertEqual(obj.majorityElement([-4, 5, -4]), -4)

    def test_star_graph_judge_class(self):
        # The judge normally supplies List; do so in the harness, not by altering source.
        obj = solution("Find Center of Star Graph", List=typing.List)
        self.assertEqual(obj.findCenter([[1, 2], [2, 3], [4, 2]]), 2)
        self.assertEqual(obj.findCenter([[5, 1], [2, 5], [5, 3]]), 5)
        self.assertEqual(obj.findCenter([[2, 4], [3, 4]]), 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
