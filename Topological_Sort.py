"""Topological ordering of a directed graph using Kahn's algorithm.
Input: n m followed by m edges u v, meaning u comes before v.
Vertices are 0..n-1. Output one valid order, or CYCLE.
Time: O(n + m); space: O(n + m).
"""
from collections import deque
import sys


def topological_sort(n, edges):
    if n < 0:
        raise ValueError("Vertex count must be nonnegative")
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Vertex outside 0..n-1")
        graph[u].append(v)
        indegree[v] += 1
    ready = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                ready.append(v)
    return order if len(order) == n else None


def main():
    if sys.argv[1:] == ["--test"]:
        edges = [(0, 2), (1, 2), (2, 3)]
        order = topological_sort(4, edges)
        assert sorted(order) == [0, 1, 2, 3]
        assert all(order.index(u) < order.index(v) for u, v in edges)
        assert topological_sort(2, [(0, 1), (1, 0)]) is None
        assert topological_sort(1, [(0, 0)]) is None
        assert topological_sort(0, []) == []
        print("All tests passed")
        return
    values = list(map(int, sys.stdin.read().split()))
    if len(values) < 2 or values[1] < 0 or len(values) != 2 + 2 * values[1]:
        raise SystemExit("Expected n m followed by m edges")
    order = topological_sort(values[0], zip(values[2::2], values[3::2]))
    if order is None:
        print("CYCLE")
    else:
        print(*order)


if __name__ == "__main__":
    main()
