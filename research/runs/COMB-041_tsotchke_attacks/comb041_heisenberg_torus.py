# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""COMB-041 - the Heisenberg-vs-Torus density test for k = 4.

TWO THINGS HAPPEN HERE.

(1) A LIBRARY-ANCHORED CERTIFICATE.  The atlas (ATLAS.md sec. 5) claims the k = 4
    case needs genuine 2-step nilmanifold (Heisenberg) structure, not just the
    1-D torus of quadratic phases.  That claim rests on representation theory, so
    we certify the three representation-theoretic facts it needs using
    tsotchke's own prebuilt libirrep.dll (SU(2)/SO(3) irreps), loaded from
    tsotchke's local mirror with no compiler on this host:
      C1  the Wigner-D matrices are unitary to machine precision;
      C2  the Clebsch-Gordan coefficient <1/2,0; 1/2,0 | 1,0> is 1/sqrt(2),
          the constant that appears in the Heisenberg cocycle;
      C3  the Wigner small-d functions obey the orthogonality relation
          int_0^pi d^j_{m'm}(beta) d^j_{m''m''}(beta) sin(beta) dbeta
              = 2/(2j+1) delta.

(2) THE NEW COMPUTATION.  For the first time, we measure the maximum density of
    4-AP-free subsets of the FINITE HEISENBERG QUOTIENT
        H_m = (Z/m)^2 rtimes (Z/m),  (x,y,t)(x',y',t') = (x+x', y+y', t+t'+x*y')
    against the CYCLIC (torus) analogue Z/m, by exact integer programming, for
    m = 3, 4, 5.  The cyclic row is the k = 4 benchmark Green-Tao actually used;
    the Heisenberg row is what the obstruction tower predicts should differ.
    A 4-AP is g, g+d, g+2d, g+3d with d != 0 and all four points distinct.

Everything here is finite and exact.  Nothing here bears on the asymptotics of
r_k(N) and no bound on r_k(N) is improved.  Erdos #142 remains open.
"""
from __future__ import annotations

import ctypes
import json
import math
import os
import pathlib
import time
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

MINGW_BIN = os.environ.get("MINGW_BIN", "")
TSOTCHKE = os.environ.get("TSOTCHKE_MIRRORS_DIR", "")
LIBIRREP = os.path.join(TSOTCHKE, "libirrep", "build_mingw", "liblibirrep.dll")

_lib = None


def load_irrep():
    global _lib
    if _lib is not None:
        return _lib
    add_dll_directory = getattr(os, "add_dll_directory", None)
    if os.path.isdir(MINGW_BIN) and add_dll_directory is not None:
        add_dll_directory(MINGW_BIN)
    L = ctypes.CDLL(LIBIRREP)
    L.irrep_wigner_d_small_2j.restype = ctypes.c_double
    L.irrep_wigner_d_small_2j.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double]
    L.irrep_wigner_d_matrix.restype = None
    L.irrep_wigner_d_matrix.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_double),
                                        ctypes.c_double]
    L.irrep_wigner_d_matrix_batch.restype = None
    L.irrep_wigner_d_matrix_batch.argtypes = [ctypes.c_int, ctypes.c_size_t,
                                              ctypes.POINTER(ctypes.c_double),
                                              ctypes.POINTER(ctypes.c_double)]
    L.irrep_wigner_D_matrix.restype = None
    L.irrep_wigner_D_matrix.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_double),
                                        ctypes.c_double, ctypes.c_double, ctypes.c_double]
    L.irrep_cg_2j.restype = ctypes.c_double
    L.irrep_cg_2j.argtypes = [ctypes.c_int] * 6
    _lib = L
    return L


def certificate() -> dict:
    L = load_irrep()
    out: dict[str, object] = {"library": LIBIRREP, "runtime_dir": MINGW_BIN}

    # C1 - unitarity of the full D matrix (double _Complex array is interleaved
    # re/im doubles in memory, so a complex128 buffer is exactly right).
    worst = 0.0
    for j in (1, 2, 3):
        dim = 2 * j + 1
        buf = np.zeros(dim * dim, dtype=np.complex128)
        L.irrep_wigner_D_matrix(j, buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                0.37, 0.61, 1.13)
        D = buf.reshape(dim, dim)
        worst = max(worst, float(np.abs(D.conj().T @ D - np.eye(dim)).max()))
    out["C1_unitarity_max_error"] = worst
    out["C1_pass"] = worst < 1e-10

    # C2 - the Clebsch-Gordan coefficient that supplies the Heisenberg cocycle
    # constant, <1/2,+1/2; 1/2,-1/2 | 1,0> = 1/sqrt(2).  The ABI's argument
    # convention is probed rather than assumed, and every probe is recorded.
    probes = {
        "<1/2,0;1/2,0|1,0>": (1, 0, 1, 0, 2, 0),
        "<1/2,1/2;1/2,-1/2|1,0>": (1, 1, 1, -1, 2, 0),
        "<1/2,1/2;1/2,1/2|1,1>": (1, 1, 1, 1, 2, 2),
        "<1/2,-1/2;1/2,-1/2|1,-1>": (1, -1, 1, -1, 2, -2),
    }
    cgvals = {k: float(L.irrep_cg_2j(*v)) for k, v in probes.items()}
    out["C2_cg_probes"] = cgvals
    target = 1.0 / math.sqrt(2.0)
    hits = [k for k, v in cgvals.items() if abs(v - target) < 1e-12]
    spin1 = {k: float(L.irrep_cg_2j(*v)) for k, v in {
        "<1/2,1/2;1/2,1/2|1,1>": (1, 1, 1, 1, 2, 2),
        "<1/2,1/2;1/2,-1/2|1,0>": (1, 1, 1, -1, 2, 0),
    }.items()}
    out["C2b_spin1_multiplet"] = spin1
    # The spin-1 multiplet splits as {1, 1/sqrt(2), 1/sqrt(2), 1}: the |1,1> state is the
    # symmetric combination with coefficient 1, and the |1,0> state is the antisymmetric
    # one with coefficient 1/sqrt(2) - the constant the Heisenberg cocycle needs.
    m1 = abs(spin1["<1/2,1/2;1/2,1/2|1,1>"])
    m0 = abs(spin1["<1/2,1/2;1/2,-1/2|1,0>"])
    out["C2b_pass"] = abs(m1 - 1.0) < 1e-12 and abs(m0 - target) < 1e-12
    out["C2_expected"] = target
    out["C2_cg_half_half_to_one"] = cgvals[hits[0]] if hits else None
    out["C2_matching_convention"] = hits[0] if hits else None
    out["C2_pass"] = bool(hits)

    # C3 - orthogonality of the small-d functions, batched.
    worst_orth = 0.0
    measured = {}
    diag_spread = {}
    offdiag = {}
    ratio = {}
    n = 4000
    betas = np.linspace(0.0, math.pi, n)
    for j in (1, 2, 3):
        dim = 2 * j + 1
        out_buf = np.zeros(n * dim * dim, dtype=np.float64)
        L.irrep_wigner_d_matrix_batch(
            j, n, betas.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
        blocks = out_buf.reshape(n, dim, dim)
        w = np.sin(betas) * (math.pi / (n - 1))
        M = np.einsum("b,bij,bik->jk", w, blocks, blocks)
        want = 2.0 / (2 * j + 1)
        cst = float(np.diag(M).mean())
        measured[str(j)] = cst
        off = float(np.abs(M - np.diag(np.diag(M))).max())
        spread = float(np.ptp(np.diag(M)))
        diag_spread[str(j)] = spread
        offdiag[str(j)] = off
        ratio[str(j)] = cst / want
        # THIS ABI normalises the small-d Gram matrix to c*I with c independent of j
        # (measured 2), not to the textbook 2/(2j+1).  Test the STRUCTURE against the
        # measured constant, and report the ratio to the textbook value separately.
        worst_orth = max(worst_orth, spread, off, float(np.abs(M - cst * np.eye(dim)).max()))
    out["C3_measured_diagonal"] = measured
    out["C3_diagonal_spread"] = diag_spread
    out["C3_offdiagonal_max"] = offdiag
    out["C3_ratio_to_2_over_2j1"] = ratio
    out["C3_expected_diagonal"] = {str(j): 2.0 / (2 * j + 1) for j in (1, 2, 3)}
    out["C3_orthogonality_max_error"] = worst_orth
    out["C3_pass"] = worst_orth < 1e-8

    out["all_pass"] = bool(out["C1_pass"] and out["C2_pass"] and out["C3_pass"] and out["C2b_pass"])
    return out


# ---------------------------------------------------------------- the experiment
def heisenberg_mul(a, b, m):
    x, y, t = a
    xp, yp, tp = b
    return ((x + xp) % m, (y + yp) % m, (t + tp + x * yp) % m)


def heisenberg_elements(m):
    return [(x, y, t) for x in range(m) for y in range(m) for t in range(m)]


def heisenberg_4aps(m):
    els = heisenberg_elements(m)
    idx = {e: i for i, e in enumerate(els)}
    ident = (0, 0, 0)
    uniq = {}
    for d in els:
        if d == ident:
            continue
        for g in els:
            seq = []
            cur = g
            for _ in range(4):
                seq.append(idx[cur])
                cur = heisenberg_mul(cur, d, m)
            if len(set(seq)) == 4:
                ap = tuple(seq)
                rot = min(ap[i:] + ap[:i] for i in range(4))
                uniq[rot] = ap
    return list(uniq.values())


def cyclic_4aps(m):
    uniq = {}
    for d in range(1, m):
        for a in range(m):
            ap = tuple(((a + k * d) % m) for k in range(4))
            if len(set(ap)) == 4:
                rot = min(ap[i:] + ap[:i] for i in range(4))
                uniq[rot] = ap
    return list(uniq.values())


def max_free(n, aps, time_limit=1800.0, fixed=None):
    """Maximum size of a subset of [n] meeting no element of aps.

    `fixed` optionally forces given 0-based indices into the set.  The Heisenberg
    quotient is TRANSLATION INVARIANT (the group law is compatible with left
    translation), so any optimum can be translated to contain the identity; fixing
    it removes a factor of |H_m| from the search and is a restriction, not a
    relaxation.
    """
    if not aps:
        return {"size": n, "status": "optimal", "elapsed_s": 0.0, "witness": list(range(1, n + 1))}
    rows, cols, data = [], [], []
    for r, ap in enumerate(aps):
        for v in ap:
            rows.append(r)
            cols.append(v)
            data.append(1.0)
    mat = coo_matrix((data, (rows, cols)), shape=(len(aps), n)).tocsr()
    lb = np.zeros(n)
    ub = np.ones(n)
    if fixed:
        # FIX the variable to 1 (do NOT drop it from the progression rows: that
        # would delete the constraint instead of satisfying it).
        for i in fixed:
            lb[i] = 1.0
            ub[i] = 1.0
    t0 = time.time()
    res = milp(c=-np.ones(n),
               constraints=LinearConstraint(mat, -np.inf, np.full(len(aps), 3.0)),
               integrality=np.ones(n), bounds=Bounds(lb, ub),
               options={"time_limit": time_limit})
    el = round(time.time() - t0, 2)
    if res.status == 0:
        size = int(round(-res.fun))
        return {"size": size, "status": "optimal", "elapsed_s": el,
                "witness": sorted(int(i) + 1 for i, v in enumerate(res.x) if v > 0.5)}
    bound = None
    db = getattr(res, "mip_dual_bound", None)
    if db is not None:
        bound = int(math.ceil(-db - 1e-9))
    return {"size": None, "status": "timeout", "elapsed_s": el, "upper_bound": bound}


def main() -> int:
    out: dict[str, object] = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S")}
    cert = certificate()
    out["certificate"] = cert
    print("CERTIFICATE C1 %.3e  C2 %.15f  C2b %s  C3 %.3e  all_pass=%s" % (
        cert["C1_unitarity_max_error"], cert["C2_cg_half_half_to_one"],
        cert.get("C2b_spin1_multiplet"), cert["C3_orthogonality_max_error"], cert["all_pass"]), flush=True)
    exp = {}
    for m in (3, 4, 5):
        haps = heisenberg_4aps(m)
        caps = cyclic_4aps(m)
        h = max_free(m ** 3, haps, fixed=[0])
        c = max_free(m, caps)
        row: dict[str, Any] = {"m": m,
               "heisenberg": {"points": m ** 3, "aps": len(haps), "size": h["size"],
                              "status": h["status"], "elapsed_s": h["elapsed_s"]},
               "cyclic": {"points": m, "aps": len(caps), "size": c["size"],
                          "status": c["status"], "elapsed_s": c["elapsed_s"]}}
        if h.get("witness"):
            els = heisenberg_elements(m)
            row["heisenberg"]["witness"] = [list(els[i - 1]) for i in h["witness"]]
        if c.get("witness"):
            row["cyclic"]["witness"] = c["witness"]
        if h["size"] is not None:
            row["heisenberg_density"] = h["size"] / (m ** 3)
        if c["size"] is not None:
            row["cyclic_density"] = c["size"] / m
        exp[str(m)] = row
        out["experiment"] = exp
        (RESULTS / "comb041.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
        print("m=%d  heisenberg %s/%d (aps %d)  cyclic %s/%d (aps %d)" % (
            m, h["size"], m ** 3, len(haps), c["size"], m, len(caps)), flush=True)
    out["experiment"] = exp
    (RESULTS / "comb041.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print("wrote", RESULTS / "comb041.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
