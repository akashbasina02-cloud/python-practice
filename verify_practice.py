"""Run representative original exercises without renaming archive files."""
from pathlib import Path
import runpy
import subprocess
import sys
import typing
import unittest
import math
import random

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


    def test_factorial(self):
        for n in (0, 1, 5, 25):
            self.assertEqual(int(run_script("Factorial of a Given Number", f"{n}\n")), math.factorial(n))

    def test_fibonacci(self):
        for n in (1, 2, 10):
            seq = []
            a,b = 0,1
            for _ in range(n):
                seq.append(a)
                a,b = b,a+b
            actual = run_script("Fibonacci Series", f"{n}\n").split(":")[-1].split()
            self.assertEqual(list(map(int,actual)),seq)

    def test_filtered_palindrome(self):
        self.assertEqual(run_script("Palindrome Check", "3\n5 9\n1 9 2 9 1\n3 9\n1 2 3\n2 9\n9 9\n"), "Yes\nNo\nYes")

    def test_stack_underflow(self):
        self.assertEqual(run_script("Valid Stack Operations", "4\n4\n1 1 0 0\n2\n0 1\n3\n1 0 0\n2\n1 1\n"), "Valid\nInvalid\nInvalid\nValid")

    def test_array_partition(self):
        obj=solution("Array Partition", List=typing.List)
        self.assertEqual(obj.arrayPairSum([1,4,3,2]),4)
        self.assertEqual(obj.arrayPairSum([-9,-3,-2,-1]),-11)

    def test_climbing_stairs_dp(self):
        obj=solution("Climbing Stairs II", List=typing.List)
        # Independent exhaustive enumerator for small valid inputs.
        def brute(costs, i=0):
            if i==len(costs):
                return 0
            return min(costs[i+j-1]+j*j+brute(costs,i+j)
                       for j in (1,2,3) if i+j<=len(costs))
        rng=random.Random(32)
        for n in range(1,8):
            costs=[rng.randrange(1,20) for _ in range(n)]
            self.assertEqual(obj.climbStairs(n,costs), brute(costs))

    def test_longest_common_substring_differential(self):
        obj=solution("Longest Common Substring")
        rng=random.Random(53)
        for _ in range(35):
            a="".join(rng.choices("abc",k=rng.randrange(8)))
            b="".join(rng.choices("abc",k=rng.randrange(8)))
            expected=max((j-i for i in range(len(a)+1) for j in range(i,len(a)+1) if a[i:j] in b),default=0)
            self.assertEqual(obj.longCommSubstr(a,b),expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
