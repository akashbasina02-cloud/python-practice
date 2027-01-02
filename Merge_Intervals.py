"""Merge overlapping closed intervals.
Input: n followed by n pairs of start/end integers.
Output: merged intervals, one per line.
Time: O(n log n), auxiliary space: O(n).
Run with --test for sample and edge-case checks.
"""
import sys


def merge_intervals(intervals):
    if any(start > end for start, end in intervals):
        raise ValueError("Interval start must not exceed end")
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def main():
    if sys.argv[1:] == ["--test"]:
        assert merge_intervals([(1, 3), (2, 6), (8, 10), (10, 12)]) == [[1, 6], [8, 12]]
        assert merge_intervals([]) == []
        assert merge_intervals([(4, 4), (-2, 0), (0, 4)]) == [[-2, 4]]
        print("All tests passed")
        return
    values = list(map(int, sys.stdin.read().split()))
    if not values or values[0] < 0 or len(values) != 1 + 2 * values[0]:
        raise SystemExit("Expected n followed by n start/end pairs")
    for start, end in merge_intervals(list(zip(values[1::2], values[2::2]))):
        print(start, end)


if __name__ == "__main__":
    main()
