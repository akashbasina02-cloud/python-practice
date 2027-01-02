"""Find the maximum of each consecutive window of length k.
Input: n k followed by n integers.
Output: maximum of each window, space-separated.
Time: O(n); auxiliary space: O(k), excluding the result.
"""
from collections import deque
import sys


def sliding_window_maximum(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and the array length")
    queue = deque()
    result = []
    for i, value in enumerate(nums):
        while queue and queue[0] <= i - k:
            queue.popleft()
        while queue and nums[queue[-1]] <= value:
            queue.pop()
        queue.append(i)
        if i >= k - 1:
            result.append(nums[queue[0]])
    return result


def main():
    if sys.argv[1:] == ["--test"]:
        assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
        assert sliding_window_maximum([-4, -1, -1], 2) == [-1, -1]
        assert sliding_window_maximum([5], 1) == [5]
        assert sliding_window_maximum([2, 1, 9], 3) == [9]
        print("All tests passed")
        return
    values = list(map(int, sys.stdin.read().split()))
    if len(values) < 2 or len(values) != values[0] + 2:
        raise SystemExit("Expected n k followed by n integers")
    print(*sliding_window_maximum(values[2:], values[1]))


if __name__ == "__main__":
    main()
