"""Finite check for L217. All matrices are indexed from 0."""
from collections import Counter


def graph_matrices(n):
    # A symmetric matrix is a disjoint union of loops and ordinary cycles.
    # Treat an undirected doubled edge as a cycle of length two.
    from itertools import combinations, permutations
    a = [[0] * n for _ in range(n)]

    def rec(vertices):
        if not vertices:
            yield [row[:] for row in a]
            return
        v = min(vertices)
        others = vertices - {v}
        for k in range(len(others) + 1):
            for chosen in combinations(sorted(others), k):
                for order in permutations(chosen):
                    if k > 1 and order[0] > order[-1]:
                        continue
                    path = (v,) + order + (v,)
                    for i, j in zip(path, path[1:]):
                        a[i][j] += 1
                        a[j][i] += 1
                    yield from rec(others - set(order))
                    for i, j in zip(path, path[1:]):
                        a[i][j] -= 1
                        a[j][i] -= 1
    yield from rec(set(range(n)))


def split_one(matrix, block, target, first):
    n = len(matrix)
    out = [[0] * (n + 1) for _ in range(n + 1)]
    def image(k):
        return k + int(k > block or (first and k == block))
    for i in range(n):
        for j in range(n):
            out[image(i)][image(j)] = matrix[i][j]
    old = image(block)
    new = block + int(not first)
    t = image(target)
    out[old][t] -= 1
    out[t][old] -= 1
    out[new][t] += 1
    out[t][new] += 1
    assert min(min(row) for row in out) >= 0
    return out


def merge(matrix, k):
    n = len(matrix)
    out = [[0] * (n - 1) for _ in range(n - 1)]
    for i in range(n):
        for j in range(n):
            out[i - (i > k)][j - (j > k)] += matrix[i][j]
    return out


def varying_ranks(matrix, k):
    total = 0
    out = []
    for col in zip(*matrix[:k+1]):
        total += sum(col)
        out.append(total)
    return out


def check(n):
    counts = Counter()
    for a in graph_matrices(n):
        assert all(sum(row) == 2 for row in a)
        counts['orbits'] += 1
        right = [max(i for i, val in enumerate(row) if val) for row in a]
        good = [k for k in range(n - 1) if right[k] <= right[k + 1]]
        if not good:
            assert all(a[i][n-1-i] == 2 for i in range(n))
            counts['closed'] += 1
        for k in good:
            fine = split_one(a, k+1, right[k+1], True)
            assert merge(fine, k+1) == a
            coarse = merge(fine, k)
            assert sum(coarse[k]) == 3
            top = varying_ranks(fine, k)
            counts['chosen_refinements'] += 1
            for t, val in enumerate(coarse[k]):
                if not val:
                    continue
                candidate = split_one(coarse, k, t, False)
                ranks = varying_ranks(candidate, k)
                assert all(r <= s for r, s in zip(ranks, top))
                assert (ranks == top) == (candidate == fine)
                counts['refinements_compared'] += 1
    assert counts['closed'] == 1
    return dict(counts)


if __name__ == '__main__':
    import sys
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for n in range(1, limit+1):
        print(n, check(n), flush=True)
