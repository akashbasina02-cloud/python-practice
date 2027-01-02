"""Minimum coins to make an amount with unlimited positive denominations.
Input: n amount followed by n denominations.
Output: minimum number of coins, or -1 if impossible.
Time: O(n * amount); auxiliary space: O(amount).
"""
import sys


def minimum_coins(coins, amount):
    if amount < 0 or any(c <= 0 for c in coins):
        raise ValueError("Amount must be nonnegative and coins positive")
    unpaid = amount + 1
    dp = [0] + [unpaid] * amount
    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x:
                dp[x] = min(dp[x], dp[x - coin] + 1)
    return -1 if dp[amount] == unpaid else dp[amount]


def main():
    if sys.argv[1:] == ["--test"]:
        assert minimum_coins([1, 2, 5], 11) == 3
        assert minimum_coins([2], 3) == -1
        assert minimum_coins([3, 4], 6) == 2
        assert minimum_coins([], 0) == 0
        assert minimum_coins([], 5) == -1
        print("All tests passed")
        return
    values = list(map(int, sys.stdin.read().split()))
    if len(values) < 2 or values[0] < 0 or len(values) != values[0] + 2:
        raise SystemExit("Expected n amount followed by n denominations")
    print(minimum_coins(values[2:], values[1]))


if __name__ == "__main__":
    main()
