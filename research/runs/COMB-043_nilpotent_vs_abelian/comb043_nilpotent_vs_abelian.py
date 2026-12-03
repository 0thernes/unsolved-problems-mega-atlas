# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""COMB-043 - the size-controlled torus-versus-nilmanifold comparison,
and the k = 5 rung of the obstruction tower.

COMB-041 compared the HEISENBERG group H_m = (Z/m)^2 rtimes (Z/m) against the
CYCLIC group Z/m.  That comparison is confounded: H_m has m^3 points and Z/m has
m.  Any density difference could be a size effect rather than a nilpotency effect.

This probe removes the confound.  Two groups with the SAME NUMBER OF POINTS, the
same number of generators and the same underlying vector space are compared:

    A_m = (Z/m)^2 x (Z/m)          ABELIAN, class 1, cocycle x*y' = 0
    H_m = (Z/m)^2 rtimes (Z/m)      class 2, cocycle x*y'

They differ in EXACTLY ONE THING: the Heisenberg cocycle.  The group law is
    (x,y,t) . (x',y',t') = (x+x', y+y', t+t' + c*x*y')   with c = 0 (A_m) or 1 (H_m).

So a density difference between A_m and H_m is attributable to the nilpotent
structure and to nothing else.  The k-AP is g, g+d, ..., g+(k-1)d with d != 0 and
all k points distinct.

The k = 5 rung of the atlas's obstruction tower (Fourier -> Bohr -> Heisenberg ->
k-step nilmanifold) is the k = 5 column: the same comparison one progression
length further up.

Both optima are computed by exact integer programming (HiGHS via scipy.optimize.milp),
with translation-symmetry breaking (the groups are translation invariant, so an
optimum may be translated to contain the identity).

Erdos #142 remains OPEN; nothing here bounds r_k(N).
"""
from __future__ import annotations

import json
import math
import pathlib
import time
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def make_group(m: int, heisenberg: bool):
    els = [(x, y, t) for x in range(m) for y in range(m) for t in range(m)]
    idx = {e: i for i, e in enumerate(els)}

    def mul(a, b):
        x, y, t = a
        xp, yp, tp = b
        c = x * yp if heisenberg else 0
        return ((x + xp) % m, (y + yp) % m, (t + tp + c) % m)

    return els, idx, mul


def k_aps(m: int, k: int, heisenberg: bool):
    els, idx, mul = make_group(m, heisenberg)
    ident = (0, 0, 0)
    uniq: dict[tuple[int, ...], tuple[int, ...]] = {}
    for d in els:
        if d == ident:
            continue
        for g in els:
            seq = []
            cur = g
            for _ in range(k):
                seq.append(idx[cur])
                cur = mul(cur, d)
            if len(set(seq)) == k:
                ap = tuple(seq)
                rot = min(ap[i:] + ap[:i] for i in range(k))
                uniq[rot] = ap
    return els, list(uniq.values())


def max_free(n: int, aps, time_limit: float = 240.0):
    """Max |A| with no ap inside A; translation symmetry lets us fix the identity."""
    if not aps:
        return {"size": n, "status": "optimal", "elapsed_s": 0.0}
    rows, cols, data = [], [], []
    for r, ap in enumerate(aps):
        for v in ap:
            rows.append(r)
            cols.append(v)
            data.append(1.0)
    mat = coo_matrix((data, (rows, cols)), shape=(len(aps), n)).tocsr()
    lb = np.zeros(n)
    ub = np.ones(n)
    lb[0] = 1.0
    ub[0] = 1.0
    t0 = time.time()
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(mat, -np.inf, np.full(len(aps), float(len(aps[0]) - 1))),
               integrality=np.ones(n), bounds=Bounds(lb, ub),
               options={"time_limit": time_limit})
    el = round(time.time() - t0, 2)
    if res.status == 0:
        return {"size": int(round(-res.fun)), "status": "optimal", "elapsed_s": el}
    bound = None
    db = getattr(res, "mip_dual_bound", None)
    if db is not None:
        bound = int(math.ceil(-db - 1e-9))
    return {"size": None, "status": "timeout", "elapsed_s": el, "upper_bound": bound}


def cyclic_k_aps(m: int, k: int):
    uniq: dict[tuple[int, ...], tuple[int, ...]] = {}
    for d in range(1, m):
        for a in range(m):
            ap = tuple(((a + i * d) % m) for i in range(k))
            if len(set(ap)) == k:
                rot = min(ap[i:] + ap[:i] for i in range(k))
                uniq[rot] = ap
    return list(uniq.values())


def main() -> int:
    out: dict[str, object] = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S")}
    rows = []
    for m in (3, 4, 5):
        rec: dict[str, Any] = {"m": m, "points_per_group": m ** 3}
        for k in (4, 5):
            for tag, heis in (("abelian_A", False), ("heisenberg_H", True)):
                els, aps = k_aps(m, k, heis)
                r = max_free(m ** 3, aps)
                rec["%s_k%d" % (tag, k)] = {"aps": len(aps), **r}
                if r["size"] is not None:
                    rec["%s_k%d" % (tag, k)]["density"] = r["size"] / (m ** 3)
                print("m=%d k=%d %-12s pts=%3d aps=%6d -> %s" % (
                    m, k, tag, m ** 3, len(aps),
                    r["size"] if r["size"] is not None else ("timeout (bound %s)" % r.get("upper_bound"))))
        caps = cyclic_k_aps(m, k)
        rc = max_free(m, caps)
        rec["cyclic_k%d" % k] = {"aps": len(caps), **rc}
        if rc["size"] is not None:
            rec["cyclic_k%d" % k]["density"] = rc["size"] / m
        rows.append(rec)
        out["runs"] = rows
        (RESULTS / "comb043.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    out["runs"] = rows
    (RESULTS / "comb043.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print("wrote", RESULTS / "comb043.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
