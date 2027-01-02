# Python Practice

<p align="center"><a href="#reproducible-validation"><img src="readme-overview.svg" width="100%" alt="PYTHON PRACTICE: 408 Learning files; 14 CI-tested files; 14 Test groups"/></a></p>

[![Try: Quick start](https://img.shields.io/badge/Try-Quick%20start-16A085?style=for-the-badge)](#reproducible-validation) [![Inspect: View validation](https://img.shields.io/badge/Inspect-View%20validation-7C3AED?style=for-the-badge)](verify_practice.py) [![CI: Verified run](https://img.shields.io/badge/CI-Verified%20run-DB2777?style=for-the-badge)](https://github.com/akashbasina02-cloud/python-practice/actions/runs/53114659350)


**408 learning files · Python 3 · Problem solving and data structures**

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](Hello.py) [![Practice](https://img.shields.io/badge/Focus-Algorithms-8B5CF6?style=for-the-badge)](#learning-map)

A practice archive of standalone exercises and online-judge-style solution snippets, from Python foundations through arrays, strings, graphs and trees. The count is source/exercise files, not a verified solved-problem count.

## Learning map

[Browse every original exercise in the complete alphabetical index](EXERCISE_INDEX.md). The historical archive paths stay unchanged.

| Topic | Representative exercises |
|---|---|
| Basics | [Greeting](Hello.py), [Even or Odd](Even%20or%20Odd), [Prime Number Checker](Prime%20Number%20Checker) |
| Strings | [Count Vowels](Count%20Vowels), [Reverse Words in a String](Reverse%20Words%20in%20a%20String) |
| Arrays | [Array Partition](Array%20Partition), [Majority Element](Majority%20Element) |
| Graphs and trees | [Find Center of Star Graph](Find%20Center%20of%20Star%20Graph), [Binary Tree Preorder Traversal](Binary%20Tree%20Preorder%20Traversal.), [Shortest Path from Source to Destination](Shortest%20Path%20from%20Source%20to%20Destination) |
| Dynamic programming | [Climbing Stairs II](Climbing%20Stairs%20II), [Longest Common Substring](Longest%20Common%20Substring) |


## New standalone practice programs

Five additional exercises, each with a documented input format and built-in `--test` self-checks. These passed local tests; the existing CI coverage below remains separate.

- [Disjoint Set Connectivity](Disjoint_Set_Connectivity.py)
- [Merge Intervals](Merge_Intervals.py)
- [Minimum Coin Change](Minimum_Coin_Change.py)
- [Sliding Window Maximum](Sliding_Window_Maximum.py)
- [Topological Sort](Topological_Sort.py)

Run a self-check with `python Merge_Intervals.py --test` (or use any of the five filenames above).

## Reproducible validation

```bash
python3 verify_practice.py
```

The standard-library test runner exercises fourteen existing files without renaming or modifying them: greeting, parity, primes, lowercase vowel counting, reverse words, majority element, and star graph center. It runs standalone programs as subprocesses, then supplies the expected judge context for the class snippets. Additional tests cover factorial, Fibonacci, filtered palindrome, stack underflow, array pairing, stair-cost dynamic programming and longest common substring. Two DP tests compare outputs against independent exhaustive reference implementations with deterministic inputs. Tests include boundary and negative inputs where applicable, and cover only each exercise's intended input contract.

The fourteen test groups were run against the original checked-in exercises. This is a representative smoke check, not a claim that the full 408-file archive is correct. No packages or account credentials are needed.

### Algorithm notes for the newly verified subset

| Exercise | Time | Extra space (excluding input/output) |
| --- | --- | --- |
| Factorial | O(n) multiplications | O(1) variables; big-integer storage grows |
| Fibonacci series | O(n) additions | O(1) variables; big-integer storage grows |
| Filtered palindrome | O(n) | O(n) |
| Valid stack operations | O(n) | O(1) counter |
| Array partition | O(n log n) | Python sort may use O(n) |
| Climbing stairs II | O(n) | O(n) |
| Longest common substring | O(nm) | O(nm) |

## Run individual examples

In the repository folder with Python 3 installed:

```bash
python Hello.py
python "Even or Odd"
python "Prime Number Checker"
```

Input `8` for Even or Odd produces `Even`; input `13` for Prime Number Checker produces `Prime Number`.

**Important:** many historical filenames do not end in `.py`; passing the filename directly to Python works for standalone scripts. Some files are coding-platform `Solution` classes or functions, and expect a judge-provided driver, typing imports or node definitions. This archive is not one application or a comprehensive tested package; read each file and provide the intended input.

[MIT License](LICENSE) · [Project portfolio](https://github.com/akashbasina02-cloud)
