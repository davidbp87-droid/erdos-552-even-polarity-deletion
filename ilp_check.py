#!/usr/bin/env python3
"""Optional ILP corroboration (scipy/HiGHS) for q = 8, 16.

Deletion variables d_v in {0,1}; a survivor v must lose at most
deg(v)-q neighbours: sum_{u in N(v)} d_u <= deg(v)-q + (q+5) d_v.
Checks: |D|=q+1 infeasible; |D|=q+2 feasible with unique solution
(re-solve forbidding the found set). Corroboration only, not the proof.
"""
import sys

import numpy as np
from scipy import sparse
from scipy.optimize import Bounds, LinearConstraint, milp

sys.path.insert(0, ".")
from verify import build


def solve(q, k, forbid=None):
    pts, adj, absol, nucleus = build(q)
    n = len(pts)
    rows, ub = [], []
    for v in range(n):
        row = np.zeros(n)
        for u in adj[v]:
            row[u] = 1.0
        row[v] -= (q + 5)
        rows.append(row)
        ub.append(len(adj[v]) - q)
    A = np.array(rows)
    ub = np.array(ub, dtype=float)
    lb = np.full(n, -np.inf)
    A = np.vstack([A, np.ones(n)])
    ub = np.append(ub, k)
    lb = np.append(lb, k)
    if forbid is not None:
        row = np.zeros(n)
        for v in forbid:
            row[v] = 1.0
        A = np.vstack([A, row])
        ub = np.append(ub, k - 1)
        lb = np.append(lb, -np.inf)
    res = milp(np.zeros(n), integrality=np.ones(n), bounds=Bounds(0, 1),
               constraints=LinearConstraint(sparse.csr_matrix(A), lb, ub))
    if res.x is None:
        return None
    return sorted(i for i, x in enumerate(res.x) if x > 0.5)


def main():
    for q in (8, 16):
        pts, adj, absol, nucleus = build(q)
        target = sorted(set(absol) | {nucleus})
        assert solve(q, q + 1) is None, q
        sol = solve(q, q + 2)
        assert sol == target, (q, sol, target)
        assert solve(q, q + 2, forbid=sol) is None, q
        print(f"q={q}: ILP OK, |D|={q+1} infeasible, |D|={q+2} unique "
              f"solution L+nucleus")
    print("PASS")


if __name__ == "__main__":
    main()
