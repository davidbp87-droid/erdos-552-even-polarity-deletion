#!/usr/bin/env python3
"""Corroboration for the even-order polarity deletion obstruction (#552).

Builds ER(q) for q = 2,4,8,16 from GF(q), checks the structural facts
used in the proof, exhaustively checks deletion sets of size q+1 and
q+2 for q = 2,4, and runs negative controls. Standard library only.
The proof itself is the hand argument in README.md; this is a check.
"""
import itertools
import random
import sys

# GF(2^k) with irreducible polynomials: x^2+x+1, x^3+x+1, x^4+x+1
POLY = {2: 0b111, 4: 0b111, 8: 0b1011, 16: 0b10011}
# note: q=2 uses GF(2) directly (elements 0,1); q=4 uses GF(4)=F2[x]/(x^2+x+1)


def gf_mul(q, a, b):
    if q == 2:
        return a & b
    k = q.bit_length() - 1
    poly = POLY[q]
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a >> k & 1:
            a ^= poly
        b >>= 1
    return r & (q - 1)


def build(q):
    pts = [(1, x, y) for x in range(q) for y in range(q)]
    pts += [(0, 1, y) for y in range(q)]
    pts += [(0, 0, 1)]
    n = len(pts)
    assert n == q * q + q + 1
    adj = [set() for _ in range(n)]
    for i, p in enumerate(pts):
        for j in range(i + 1, n):
            r = pts[j]
            s = 0
            for t in range(3):
                s ^= gf_mul(q, p[t], r[t])
            if s == 0:
                adj[i].add(j)
                adj[j].add(i)
    absol = [i for i, p in enumerate(pts)
             if (gf_mul(q, p[0], p[0]) ^ gf_mul(q, p[1], p[1])
                 ^ gf_mul(q, p[2], p[2])) == 0]
    nucleus = pts.index((1, 1, 1))
    return pts, adj, absol, nucleus


def min_deg_after(adj, deleted):
    d = set(deleted)
    return min(sum(1 for u in adj[v] if u not in d)
               for v in range(len(adj)) if v not in d)


def check_q(q):
    pts, adj, absol, nucleus = build(q)
    n = len(pts)
    # absolute points: q+1 of them, forming the line x0+x1+x2=0
    assert len(absol) == q + 1, (q, len(absol))
    assert all(pts[i][0] ^ pts[i][1] ^ pts[i][2] == 0 for i in absol)
    assert nucleus not in absol
    # degrees
    for i in range(n):
        expect = q if i in absol else q + 1
        assert len(adj[i]) == expect, (q, i, len(adj[i]), expect)
    # nucleus adjacent exactly to absolutes
    assert adj[nucleus] == set(absol)
    # C4-free: at most one common neighbour per pair
    for i, j in itertools.combinations(range(n), 2):
        assert len(adj[i] & adj[j]) <= 1, (q, i, j)
    # equality graph: delete L + nucleus -> q-regular on q^2-1 vertices
    D = set(absol) | {nucleus}
    surv = [v for v in range(n) if v not in D]
    assert len(surv) == q * q - 1
    for v in surv:
        assert sum(1 for u in adj[v] if u not in D) == q
    # negative controls
    assert min_deg_after(adj, absol) == 0          # nucleus isolated
    for v in absol:
        assert min_deg_after(adj, D - {v}) < q     # one absolute restored
    assert min_deg_after(adj, D - {nucleus}) == 0  # nucleus restored alone
    print(f"q={q}: structure OK, |V|={n}, absolutes={len(absol)}, "
          f"equality graph {q}-regular on {len(surv)} vertices")
    return pts, adj, absol, nucleus


def exhaustive(q):
    pts, adj, absol, nucleus = build(q)
    n = len(pts)
    target = set(absol) | {nucleus}
    cnt1 = 0
    for D in itertools.combinations(range(n), q + 1):
        if min_deg_after(adj, D) >= q:
            cnt1 += 1
    assert cnt1 == 0, (q, cnt1)
    good = []
    for D in itertools.combinations(range(n), q + 2):
        if min_deg_after(adj, D) >= q:
            good.append(set(D))
    assert good == [target], (q, good)
    print(f"q={q}: exhaustive OK, no deletion of {q+1} keeps delta>={q}; "
          f"unique deletion of {q+2} is L+nucleus")


def sampled(q, trials=2000, seed=552):
    pts, adj, absol, nucleus = build(q)
    n = len(pts)
    rng = random.Random(seed)
    for _ in range(trials):
        D = rng.sample(range(n), q + 1)
        assert min_deg_after(adj, D) < q
    print(f"q={q}: {trials} seeded random deletions of {q+1} vertices "
          f"all have delta<{q} (illustrative)")


def main():
    for q in (2, 4, 8, 16):
        check_q(q)
    for q in (2, 4):
        exhaustive(q)
    for q in (8, 16):
        sampled(q)
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
