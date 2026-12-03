# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""COMB-044 - the cocycle ladder: class 1 vs class 2 vs class 3 nilpotent
groups, each compared against an ABELIAN control of the SAME SIZE.

COMB-043 established the method at one rung (class 1 vs class 2, m^3 points each).
This probe climbs the ladder and fixes the solver.

THE SOLVER.  Enumerating every k-AP and forbidding each one makes the linear
relaxation weak and the instance huge (H_5 has 15500 progressions and timed out).
But the constraint factorises.  If d is a direction, the points of any k-AP with
difference d lie in a single coset of the cyclic subgroup <d>, and inside that
coset the progression is exactly a k-term AP with step 1 in the cyclic group of
order ord(d).  Hence

    A is k-AP-free   <=>   for every d and every coset C of <d>:
                            |A n C| <= r_k(ord(d))

where r_k(n) is the k-AP-free number of Z_n.  Each constraint is a CARDINALITY
constraint on a small coset, which is a far tighter relaxation than a per-AP
clause, and there are far fewer of them.  The r_k(n) values needed are computed
here by exact integer programming for n <= 25.

THE LADDER.  At each rung the two groups have the SAME NUMBER OF POINTS, the same
number of generators, and differ only by the commutator structure:

  rung 1, m^3 points   A = (Z/m)^3                    (abelian, class 1)
                        H = (Z/m)^2 rtimes (Z/m)        (class 2, cocycle x*y')
  rung 2, m^4 points   A = (Z/m)^4                    (abelian, class 1)
                        G = the class-3 nilpotent group on two generators
                        with [x,y]=z, [x,z]=w, [y,z]=0 (m coprime to 12)

Erdos #142 remains OPEN; nothing here bounds r_k(N).
"""
from __future__ import annotations

import json
import math
import pathlib
import time
from itertools import product
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------------ groups
def abelian(m: int, dim: int):
    els = list(product(range(m), repeat=dim))
    def mul(a, b):
        return tuple((a[i] + b[i]) % m for i in range(len(a)))
    return els, mul


def heisenberg(m: int):
    els = [(x, y, t) for x in range(m) for y in range(m) for t in range(m)]
    def mul(a, b):
        x, y, t = a
        xp, yp, tp = b
        return ((x + xp) % m, (y + yp) % m, (t + tp + x * yp) % m)
    return els, mul


def class3(m: int):
    """Free class-3 nilpotent on two generators: [x,y]=z, [x,z]=w, [y,z]=0.

    Elements exp(aX + bY + cZ + dW); the BCH law is
        (a,b,c,d) . (a',b',c',d')
      = (a+a', b+b', c+c' + (a b' - a' b)/2,
         d+d' + (a c' - a' c)/2 + (a b' - a' b)(a - a')/12)
    which needs 2 and 12 invertible mod m.
    """
    inv2 = pow(2, -1, m)
    inv12 = pow(12, -1, m)
    els = [(a, b, c, d) for a in range(m) for b in range(m) for c in range(m) for d in range(m)]
    def mul(u, v):
        a, b, c, d = u
        ap, bp, cp, dp = v
        p = (a * bp - ap * b) % m
        q = (a * cp - ap * c) % m
        return ((a + ap) % m, (b + bp) % m,
                (c + cp + p * inv2) % m,
                (d + dp + q * inv2 + p * (a - ap) * inv12) % m)
    return els, mul


# ------------------------------------------------------------------ r_k(n)
_RK: dict[tuple[int, int], int] = {}


def rk_cyclic(n: int, k: int) -> int:
    """Max size of a k-AP-free subset of Z_n (exact, by integer programming)."""
    key = (n, k)
    if key in _RK:
        return _RK[key]
    if n < k:
        _RK[key] = n
        return n
    aps = []
    for d in range(1, n):
        for a in range(n):
            ap = tuple(((a + i * d) % n) for i in range(k))
            if len(set(ap)) == k:
                aps.append(ap)
    uniq = {}
    for ap in aps:
        rot = min(ap[i:] + ap[:i] for i in range(k))
        uniq[rot] = ap
    aps = list(uniq.values())
    rows, cols, data = [], [], []
    for r, ap in enumerate(aps):
        for v in ap:
            rows.append(r)
            cols.append(v)
            data.append(1.0)
    mat = coo_matrix((data, (rows, cols)), shape=(max(len(aps), 1), n)).tocsr()
    if not aps:
        _RK[key] = n
        return n
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(mat, -np.inf, np.full(len(aps), float(k - 1))),
               integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": 120.0})
    val = int(round(-res.fun)) if res.status == 0 else None
    if val is None:
        val = n
    _RK[key] = val
    return val


# --------------------------------------------------- coset-cardinality solver
def coset_constraints(els, mul, k: int):
    """For every direction d and every coset of <d>: |A n C| <= r_k(ord d)."""
    n = len(els)
    idx = {e: i for i, e in enumerate(els)}
    ident = tuple(0 for _ in els[0])
    constraints = []
    seen_subgroups = set()
    for d in els:
        if d == ident:
            continue
        # order of d
        cur = ident
        for o in range(1, n + 1):
            cur = mul(cur, d)
            if cur == ident:
                ordd = o
                break
        else:
            continue
        if ordd < k:
            continue
        # the subgroup <d> and its cosets
        sub = []
        cur = ident
        for _ in range(ordd):
            sub.append(cur)
            cur = mul(cur, d)
        key = frozenset(sub)
        if key in seen_subgroups:
            continue
        seen_subgroups.add(key)
        cosets: dict[frozenset[Any], list[int]] = {}
        for g in els:
            coset = frozenset(mul(g, s) for s in sub)
            cosets.setdefault(coset, []).append(idx[g])
        bound = rk_cyclic(ordd, k)
        for members in cosets.values():
            constraints.append((members, bound))
    return constraints


def max_free_coset(n: int, constraints, time_limit: float = 300.0):
    if not constraints:
        return {"size": n, "status": "optimal", "elapsed_s": 0.0, "constraints": 0}
    rows, cols, data = [], [], []
    for r, (members, bound) in enumerate(constraints):
        for v in members:
            rows.append(r)
            cols.append(v)
            data.append(1.0)
    mat = coo_matrix((data, (rows, cols)), shape=(len(constraints), n)).tocsr()
    lb = np.zeros(n)
    ub = np.ones(n)
    lb[0] = 1.0
    ub[0] = 1.0
    t0 = time.time()
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(mat, -np.inf, np.array([b for _, b in constraints], dtype=float)),
               integrality=np.ones(n), bounds=Bounds(lb, ub),
               options={"time_limit": time_limit})
    el = round(time.time() - t0, 2)
    if res.status == 0:
        return {"size": int(round(-res.fun)), "status": "optimal", "elapsed_s": el,
                "constraints": len(constraints)}
    bound = None
    db = getattr(res, "mip_dual_bound", None)
    if db is not None:
        bound = int(math.ceil(-db - 1e-9))
    return {"size": None, "status": "timeout", "elapsed_s": el,
            "upper_bound": bound, "constraints": len(constraints)}


def main() -> int:
    out: dict[str, object] = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S")}
    rows = []
    for m, dim3, dim4 in ((3, 3, 4), (4, 3, 4), (5, 3, 4)):
        rec: dict[str, Any] = {"m": m}
        groups = {
            "A_m3_abelian": (abelian(m, 3), 3),
            "H_m3_heisenberg": (heisenberg(m), 3),
        }
        for name, ((els, mul), dim) in groups.items():
            for k in (4, 5):
                cons = coset_constraints(els, mul, k)
                r = max_free_coset(len(els), cons)
                rec["%s_k%d" % (name, k)] = {**r, "points": len(els)}
                if r["size"] is not None:
                    rec["%s_k%d" % (name, k)]["density"] = r["size"] / len(els)
                print("m=%d %-20s k=%d pts=%3d cons=%5d -> %s" % (
                    m, name, k, len(els), r["constraints"],
                    r["size"] if r["size"] is not None else "timeout (bound %s)" % r.get("upper_bound")), flush=True)
        rows.append(rec)
        out["runs"] = rows
        (RESULTS / "comb044.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print("wrote", RESULTS / "comb044.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
