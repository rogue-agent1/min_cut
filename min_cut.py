#!/usr/bin/env python3
"""Minimum cut — Karger's randomized algorithm. Zero deps."""
import random, copy

def karger_min_cut(n, edges, trials=None):
    if trials is None: trials = n * n
    best = float('inf')
    for _ in range(trials):
        parent = list(range(n)); size = [1]*n
        def find(x):
            while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
            return x
        def union(a, b):
            a, b = find(a), find(b)
            if a == b: return
            if size[a] < size[b]: a, b = b, a
            parent[b] = a; size[a] += size[b]
        remaining = n
        e = list(edges); random.shuffle(e)
        for u, v in e:
            if remaining <= 2: break
            if find(u) != find(v):
                union(u, v); remaining -= 1
        cut = sum(1 for u, v in edges if find(u) != find(v))
        best = min(best, cut)
    return best

def test():
    random.seed(42)
    # Simple graph: 0-1-2-3, 0-2, 1-3 → min cut = 2
    edges = [(0,1),(1,2),(2,3),(0,2),(1,3),(0,3)]
    cut = karger_min_cut(4, edges, trials=100)
    assert cut <= 3, f"Min cut should be ≤ 3, got {cut}"
    # Two clusters connected by 1 edge → min cut = 1
    edges2 = [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(2,3)]
    cut2 = karger_min_cut(6, edges2, trials=200)
    assert cut2 == 1, f"Expected min cut 1, got {cut2}"
    print(f"Min cut (4-node): {cut}")
    print(f"Min cut (2-cluster): {cut2}")
    print("All tests passed!")

if __name__ == "__main__": test()
