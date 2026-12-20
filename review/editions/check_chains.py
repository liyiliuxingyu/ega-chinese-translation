"""Check the finite orders in R841 (EGA 0_IV, 14.3.3).
Run python review/editions/check_chains.py. Only the standard library is used.
Counts refer to orders compatible with a fixed linear extension, not to
isomorphism classes. Every finite partial order admits such a labelling.
"""
from itertools import combinations


def lengths(n, rel):
    # Strict order indexed in a fixed linear extension.
    right = [{j for j in range(i+1, n) if (i, j) in rel} for i in range(n)]
    if any(not right[j].issubset(right[i]) for i in range(n) for j in right[i]):
        return None
    mins = set(range(n)).difference(*right)
    maxs = {i for i in range(n) if not right[i]}
    paths = [[set() for _ in range(n)] for _ in range(n)]
    for i in reversed(range(n)):
        paths[i][i] = {0}
        for j in right[i].difference(*(right[h] for h in right[i])):
            for k in range(j, n):
                paths[i][k].update(m+1 for m in paths[j][k])
    assert all(bool(paths[i][j]) == (j in right[i] or i == j)
               for i in range(n) for j in range(n))
    below = [max(d for i in range(n) for d in paths[i][j]) for j in range(n)]
    above = [max(d for lengths in row for d in lengths) for row in paths]
    pure = len({below[j] for j in maxs}) == len({above[i] for i in mins}) == 1
    cat = all(len(a) <= 1 for row in paths for a in row)
    maximal = {d for i in mins for j in maxs for d in paths[i][j]}
    full = all(a+b == max(above) for a, b in zip(above, below))
    return pure and cat, maximal, full


def check_small():
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        valid = weak_only = 0
        for mask in range(1 << len(pairs)):
            rel = {ij for j, ij in enumerate(pairs) if mask & (1 << j)}
            data = lengths(n, rel)
            if data is None:
                continue
            valid += 1
            weak, maximal, full = data
            if weak and len(maximal) > 1:
                weak_only += 1
                assert n == 6 and maximal == {1, 2} and full
        assert (weak_only > 0) == (n == 6)
        print(n, valid, weak_only)


def check_examples():
    # R139: the printed labels of the nine vertices are x,u,v,p,y,r,s,e,q.
    rel = set()
    for row in ((0, 1, 2, 3), (4, 5, 6, 8), (0, 7, 8)):
        rel.update(combinations(row, 2))
    assert lengths(9, rel) == (True, {2, 3}, False)
    for d in range(2, 19):
        n = 2*d + 2
        rel = set(combinations(range(d+1), 2))
        rel.update(combinations(range(d+1, n), 2))
        rel.add((0, n-1))
        assert lengths(n, rel) == (True, {1, d}, True)
    print("R139 and R841 finite orders verified")


if __name__ == "__main__":
    check_small()
    check_examples()
