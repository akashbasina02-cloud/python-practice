"""Count connected components with a disjoint-set union (DSU).
Input: n m followed by m undirected edges with vertices numbered 0..n-1.
Output: number of connected components.
Time: O(n + m alpha(n)) amortized; space: O(n) excluding input.
"""
import sys


def count_components(n, edges):
    if n < 0:
        raise ValueError("Vertex count must be nonnegative")
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = n
    for a, b in edges:
        if not (0 <= a < n and 0 <= b < n):
            raise ValueError("Vertex outside 0..n-1")
        a, b = find(a), find(b)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        count -= 1
    return count


def main():
    if sys.argv[1:] == ["--test"]:
        assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
        assert count_components(4, []) == 4
        assert count_components(3, [(0, 0), (0, 1), (1, 0), (1, 2)]) == 1
        assert count_components(0, []) == 0
        print("All tests passed")
        return
    values = list(map(int, sys.stdin.read().split()))
    if len(values) < 2 or values[1] < 0 or len(values) != 2 + 2 * values[1]:
        raise SystemExit("Expected n m followed by m edges")
    print(count_components(values[0], zip(values[2::2], values[3::2])))


if __name__ == "__main__":
    main()
