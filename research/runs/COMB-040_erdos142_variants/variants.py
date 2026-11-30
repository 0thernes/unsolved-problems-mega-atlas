# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""Ten exact variants of the Erdos #142 progression-free object, plus the standard object.

DEFINITIONS (all sets A are subsets of [N] = {1, ..., N})

  V1  midpoint_erosion   A_0 = [N]; delete *simultaneously* every element b of A_t
                         that is the midpoint of a 3-term AP (a, b, c) with a, c in A_t
                         and a != c; repeat until a fixpoint is reached.  Reported:
                         |A_infty(N)| and the number of deletion rounds T(N).
  V2  gap_sequence       A is 3-AP-free and the set of its consecutive gaps
                         {a_{i+1} - a_i} is itself 3-AP-free (as a set of values).
  V3  bounded_gap        A is 3-AP-free and every consecutive gap is <= G.
  V4  carryless_xor      no pairwise distinct a, b, c in A with (a XOR c) == 2b.
  V5  twin_disjoint      R, B disjoint 3-AP-free subsets of [N]; maximise |R| + |B|
                         and, separately, maximise min(|R|, |B|).
  V6  maximal_vs_max     (a) maximum size of a maximal (unextendable) 3-AP-free set,
                         (b) minimum size of such a set (a saturated set).
  V7  parity_locked      A is 3-AP-free, the mixed-parity progressions are therefore
                         forbidden as well, and |A & evens| = |A & odds|.
  V8  modular            A mod p contains no 3-term AP modulo p (distinct residues).
  V9  klein_bottle       A contains no (a, b, c) with a + c = 2b and none with
                         a + c + 2b = 2N + 2 (reflection-wrapped), a != c, all distinct.
  V10 amgm               A contains no a + c = 2b and no a * c = b^2 with a != c.

STANDARD OBJECT
  r_3(N)                 maximum size of a 3-AP-free subset of [N].

TWO INDEPENDENT METHODS PER VARIANT
  Method A  pure-Python exact search: bitmask branch and bound over the forbidden
            3-uniform hypergraph, greedy seeding, and admissible popcount bounds
            (the same device as the prior art in
            research/runs/COMB-039_erdos142_local_density/mcode_rk.py and
            the Rust probes of the Neon-4 dossier).
  Method B  HiGHS integer programming through scipy.optimize.milp, with a
            variant-specific formulation that is *not* a copy of method A.

Both methods are cross-checked on every N and every witness is re-verified by a
checker written directly from the definitions above.

Everything here is deterministic: no randomness, no network, no wall-clock
dependence in the computed values.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Sequence

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

Triple = tuple[int, int, int]
"""A forbidden triple of elements of [N], stored sorted ascending (1-based)."""

INF = float("inf")


# ======================================================================================
# forbidden-triple generators (one per constraint family)
# ======================================================================================
def ap_triples(n: int) -> list[Triple]:
    """Every 3-term arithmetic progression a < b < c inside [n] (so a + c = 2b)."""
    out: list[Triple] = []
    for a in range(1, n + 1):
        for c in range(a + 2, n + 1, 2):
            out.append((a, (a + c) // 2, c))
    return out


def xor_triples(n: int) -> list[Triple]:
    """Every {a, b, c} with a XOR c == 2b and a, b, c pairwise distinct."""
    out: list[Triple] = []
    for a in range(1, n + 1):
        for c in range(a + 1, n + 1):
            x = a ^ c
            if x % 2 == 0:
                b = x // 2
                if 1 <= b <= n and b != a and b != c:
                    lo, mid, hi = sorted((a, b, c))
                    out.append((lo, mid, hi))
    return sorted(set(out))


def gp_triples(n: int) -> list[Triple]:
    """Every geometric progression a < b < c inside [n] with a * c == b * b."""
    out: list[Triple] = []
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            sq = b * b
            if sq % a == 0:
                c = sq // a
                if b < c <= n:
                    out.append((a, b, c))
    return out


def klein_bottle_triples(n: int) -> list[Triple]:
    """Standard 3-APs plus the reflection-wrapped progressions a + c + 2b = 2N + 2."""
    out: list[Triple] = list(ap_triples(n))
    for a in range(1, n + 1):
        for c in range(a + 1, n + 1):
            rest = 2 * n + 2 - a - c
            if rest > 0 and rest % 2 == 0:
                b = rest // 2
                if 1 <= b <= n and b != a and b != c:
                    lo, mid, hi = sorted((a, b, c))
                    out.append((lo, mid, hi))
    return sorted(set(out))


def gap_value_aps(max_gap: int) -> list[Triple]:
    """Every 3-term AP (d1, d2, d3) of *gap values* with d1 < d2 < d3 and d1 + d3 = 2d2."""
    out: list[Triple] = []
    for d1 in range(1, max_gap + 1):
        for d2 in range(d1 + 1, max_gap + 1):
            d3 = 2 * d2 - d1
            if d3 > max_gap:
                break
            out.append((d1, d2, d3))
    return out


def modular_ap_triples(p: int) -> list[Triple]:
    """Every triple of distinct residues r1, r2, r3 mod p with r1 + r3 == 2r2 (mod p)."""
    out: list[Triple] = []
    for r2 in range(p):
        for r1 in range(p):
            r3 = (2 * r2 - r1) % p
            if r1 != r3 and r1 != r2 and r3 != r2:
                out.append(tuple(sorted((r1, r2, r3))))  # type: ignore[arg-type]
    return sorted(set(out))


# ======================================================================================
# method A: bitmask branch and bound over a 3-uniform hypergraph
# ======================================================================================
def bad_pair_matrix(n: int, triples: Sequence[Triple]) -> list[list[int]]:
    """bad[u][v] = bitmask of the w with {u, v, w} a forbidden triple (0-based indices)."""
    bad = [[0] * n for _ in range(n)]
    for a, b, c in triples:
        for u, v, w in ((a - 1, b - 1, c - 1), (a - 1, c - 1, b - 1), (b - 1, c - 1, a - 1)):
            bad[u][v] |= 1 << w
            bad[v][u] |= 1 << w
    return bad


def _greedy_independent(n: int, bad: Sequence[Sequence[int]]) -> int:
    """Greedy seed: take the smallest element that no chosen pair forbids."""
    mask = 0
    ban = 0
    for i in range(n):
        if (ban >> i) & 1:
            continue
        m = mask
        while m:
            x = (m & -m).bit_length() - 1
            ban |= bad[x][i]
            m &= m - 1
        mask |= 1 << i
    return mask


def _greedy_degree(n: int, bad: Sequence[Sequence[int]]) -> int:
    """Degree-greedy seed: repeatedly take the admissible element that forbids least.

    Deterministic tie-break by smallest index.  This seed is usually optimal for the
    progression hypergraphs, which makes the branch-and-bound pruning far stronger.
    """
    mask = 0
    ban = 0
    remaining = set(range(n))
    while True:
        best = -1
        best_cost = -1
        for i in sorted(remaining):
            if (ban >> i) & 1:
                continue
            cost = 0
            m = mask
            while m:
                x = (m & -m).bit_length() - 1
                cost += bad[x][i].bit_count()
                m &= m - 1
            if best < 0 or cost < best_cost:
                best, best_cost = i, cost
        if best < 0:
            return mask
        m = mask
        while m:
            x = (m & -m).bit_length() - 1
            ban |= bad[x][best]
            m &= m - 1
        mask |= 1 << best
        remaining.discard(best)


def _seed_mask(n: int, bad: Sequence[Sequence[int]]) -> int:
    """Best of two deterministic greedy seeds."""
    return max(_greedy_independent(n, bad), _greedy_degree(n, bad),
               key=lambda m: m.bit_count())


def max_independent_bnb(n: int, triples: Sequence[Triple]) -> tuple[int, list[int]]:
    """Exact maximum independent set of a 3-uniform hypergraph by branch and bound.

    Returns (size, witness as a sorted list of 1-based elements).
    """
    bad = bad_pair_matrix(n, triples)
    full = (1 << n) - 1
    best_mask = _seed_mask(n, bad)
    best_size = best_mask.bit_count()

    def dfs(idx: int, cur: int, size: int, ban: int) -> None:
        nonlocal best_mask, best_size
        if size > best_size:
            best_size = size
            best_mask = cur
        if idx >= n:
            return
        avail = full & ~((1 << idx) - 1) & ~ban
        if size + avail.bit_count() <= best_size:
            return
        nxt = (avail & -avail).bit_length() - 1
        new_ban = ban
        m = cur
        while m:
            x = (m & -m).bit_length() - 1
            new_ban |= bad[x][nxt]
            m &= m - 1
        dfs(nxt + 1, cur | (1 << nxt), size + 1, new_ban)
        dfs(nxt + 1, cur, size, ban)

    dfs(0, 0, 0, 0)
    return best_size, [i + 1 for i in range(n) if (best_mask >> i) & 1]


def min_maximal_independent(n: int, triples: Sequence[Triple]) -> tuple[int, list[int]]:
    """Exact minimum size of a maximal (unextendable) independent set.

    A set S is maximal iff every element outside S is forbidden by a pair of S,
    i.e. iff S together with its ban mask covers [n].  The search enumerates every
    independent set and keeps the smallest maximal one.
    """
    bad = bad_pair_matrix(n, triples)
    full = (1 << n) - 1
    best_size = n + 1
    best_mask = 0

    def dfs(idx: int, cur: int, size: int, ban: int) -> None:
        nonlocal best_size, best_mask
        if (cur | ban) == full:
            if size < best_size:
                best_size = size
                best_mask = cur
            return
        if size + 1 >= best_size:
            return
        if idx >= n:
            return
        avail = full & ~((1 << idx) - 1) & ~ban
        if avail == 0:
            return
        nxt = (avail & -avail).bit_length() - 1
        new_ban = ban
        m = cur
        while m:
            x = (m & -m).bit_length() - 1
            new_ban |= bad[x][nxt]
            m &= m - 1
        dfs(nxt + 1, cur | (1 << nxt), size + 1, new_ban)
        dfs(nxt + 1, cur, size, ban)

    dfs(0, 0, 0, 0)
    if best_size > n:
        raise RuntimeError("no maximal independent set found")
    return best_size, [i + 1 for i in range(n) if (best_mask >> i) & 1]


# ======================================================================================
# method B: HiGHS integer programming
# ======================================================================================
class LinearProgram:
    """Minimal, deterministic linear/integer program builder on top of scipy.sparse."""

    def __init__(self) -> None:
        self.names: list[str] = []
        self.lb: list[float] = []
        self.ub: list[float] = []
        self.obj: list[float] = []
        self.rows: list[dict[int, float]] = []
        self.row_lb: list[float] = []
        self.row_ub: list[float] = []

    def var(self, name: str, lb: float = 0.0, ub: float = 1.0) -> int:
        self.names.append(name)
        self.lb.append(lb)
        self.ub.append(ub)
        self.obj.append(0.0)
        return len(self.names) - 1

    def set_objective(self, coefficients: dict[int, float]) -> None:
        for idx, value in coefficients.items():
            self.obj[idx] = value

    def add_row(self, coefficients: dict[int, float], lb: float, ub: float) -> None:
        self.rows.append(dict(coefficients))
        self.row_lb.append(lb)
        self.row_ub.append(ub)

    def solve(self, time_limit: float = 600.0) -> tuple[float, list[int]]:
        """Solve to proven optimality; raise RuntimeError if HiGHS does not prove it."""
        nvars = len(self.names)
        rows: list[int] = []
        cols: list[int] = []
        data: list[float] = []
        for r, coeffs in enumerate(self.rows):
            for c, value in coeffs.items():
                if value != 0.0:
                    rows.append(r)
                    cols.append(c)
                    data.append(value)
        matrix = coo_matrix((data, (rows, cols)), shape=(len(self.rows), nvars)).tocsr()
        result = milp(
            c=np.asarray(self.obj, dtype=float),
            constraints=LinearConstraint(matrix, np.asarray(self.row_lb, dtype=float),
                                         np.asarray(self.row_ub, dtype=float)),
            integrality=np.ones(nvars),
            bounds=Bounds(np.asarray(self.lb, dtype=float), np.asarray(self.ub, dtype=float)),
            options={"time_limit": time_limit, "mip_rel_gap": 0.0},
        )
        if result.status != 0:
            raise RuntimeError(f"HiGHS did not prove optimality: {result.message}")
        return float(result.fun), [int(round(v)) for v in result.x]


def milp_max_independent(n: int, triples: Sequence[Triple]) -> tuple[int, list[int]]:
    """Maximise |A| subject to every forbidden triple meeting A in at most two points."""
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    for a, b, c in triples:
        lp.add_row({x[a - 1]: 1.0, x[b - 1]: 1.0, x[c - 1]: 1.0}, -INF, 2.0)
    lp.set_objective({x[i]: -1.0 for i in range(n)})
    obj, values = lp.solve()
    return -int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]


def milp_min_maximal(n: int, triples: Sequence[Triple]) -> tuple[int, list[int]]:
    """Minimise |A| subject to A being 3-AP-free and maximal (every excluded point closes an AP)."""
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    by_point: dict[int, list[Triple]] = {i: [] for i in range(1, n + 1)}
    for t in triples:
        for i in t:
            by_point[i].append(t)
    for a, b, c in triples:
        lp.add_row({x[a - 1]: 1.0, x[b - 1]: 1.0, x[c - 1]: 1.0}, -INF, 2.0)
    for i in range(1, n + 1):
        supports = by_point[i]
        if not supports:
            lp.add_row({x[i - 1]: 1.0}, 1.0, INF)  # isolated point must be in A
            continue
        ys = []
        for t in supports:
            others = [j for j in t if j != i]
            y = lp.var(f"y{i}_{t[0]}_{t[1]}_{t[2]}")
            ys.append(y)
            lp.add_row({y: 1.0, x[others[0] - 1]: -1.0}, -INF, 0.0)
            lp.add_row({y: 1.0, x[others[1] - 1]: -1.0}, -INF, 0.0)
        row = {x[i - 1]: 1.0}
        for y in ys:
            row[y] = row.get(y, 0.0) + 1.0
        lp.add_row(row, 1.0, INF)
    lp.set_objective({x[i]: 1.0 for i in range(n)})
    obj, values = lp.solve()
    return int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]


# ======================================================================================
# independent checkers (written straight from the definitions)
# ======================================================================================
def is_ap_free(a: Iterable[int]) -> bool:
    """True iff no distinct x, y, z of a satisfy x + z == 2y."""
    items = sorted(set(a))
    s = set(items)
    for y in items:
        for x in items:
            if x == y:
                continue
            z = 2 * y - x
            if z != x and z in s:
                return False
    return True


def is_gap_sequence_free(a: Iterable[int]) -> bool:
    """True iff the set of distinct consecutive gaps of a contains no 3-term AP."""
    items = sorted(set(a))
    gaps = {items[i + 1] - items[i] for i in range(len(items) - 1)}
    ordered = sorted(gaps)
    for i, g1 in enumerate(ordered):
        for g2 in ordered[i + 1:]:
            g3 = 2 * g2 - g1
            if g3 > g2 and g3 in gaps:
                return False
    return True


def has_bounded_gap(a: Iterable[int], g: int) -> bool:
    """True iff every consecutive gap of a is at most g."""
    items = sorted(set(a))
    return all(items[i + 1] - items[i] <= g for i in range(len(items) - 1))


def is_xor_free(a: Iterable[int]) -> bool:
    """True iff no pairwise distinct x, y, z of a satisfy x ^ z == 2y."""
    items = sorted(set(a))
    s = set(items)
    for x in items:
        for z in items:
            if x >= z:
                continue
            y = (x ^ z) // 2
            if (x ^ z) % 2 == 0 and y in s and y != x and y != z:
                return False
    return True


def is_amgm_free(a: Iterable[int]) -> bool:
    """True iff a contains neither a + c == 2b nor a * c == b^2 (a != c)."""
    items = sorted(set(a))
    s = set(items)
    for x in items:
        for z in items:
            if x >= z:
                continue
            if (x + z) % 2 == 0 and (x + z) // 2 in s:
                return False
            for b in items:
                if b != x and b != z and x * z == b * b:
                    return False
    return True


def is_klein_free(a: Iterable[int], n: int) -> bool:
    """True iff a contains no standard and no reflection-wrapped 3-term progression."""
    items = sorted(set(a))
    s = set(items)
    for x in items:
        for z in items:
            if x >= z:
                continue
            if (x + z) % 2 == 0 and (x + z) // 2 in s:
                return False
            rest = 2 * n + 2 - x - z
            if rest > 0 and rest % 2 == 0:
                y = rest // 2
                if y in s and y != x and y != z:
                    return False
    return True


def is_modular_free(a: Iterable[int], p: int) -> bool:
    """True iff the residues of a modulo p contain no 3-term AP with distinct residues."""
    residues = {x % p for x in a}
    for r2 in residues:
        for r1 in residues:
            if r1 == r2:
                continue
            r3 = (2 * r2 - r1) % p
            if r3 != r1 and r3 != r2 and r3 in residues:
                return False
    return True


def is_maximal_ap_free(a: Iterable[int], n: int) -> bool:
    """True iff a is 3-AP-free and no further element of [n] can be added."""
    items = sorted(set(a))
    if not is_ap_free(items):
        return False
    s = set(items)
    for candidate in range(1, n + 1):
        if candidate in s:
            continue
        if is_ap_free(sorted(s | {candidate})):
            return False
    return True


def is_parity_locked(a: Iterable[int]) -> bool:
    """True iff a is 3-AP-free and has as many even as odd elements."""
    items = sorted(set(a))
    if not is_ap_free(items):
        return False
    evens = sum(1 for x in items if x % 2 == 0)
    odds = len(items) - evens
    return evens == odds


# ======================================================================================
# shared helpers for the constrained searches
# ======================================================================================
def _valid_seed(n: int, bad: Sequence[Sequence[int]], validator: Callable[[list[int]], bool]) -> int:
    """Largest deterministic greedy seed that satisfies the variant's own constraint.

    `validator` receives the candidate as a sorted list of 1-based elements.
    """
    best = 0
    for candidate in (_greedy_independent(n, bad), _greedy_degree(n, bad)):
        items = [i + 1 for i in range(n) if (candidate >> i) & 1]
        if candidate.bit_count() > best.bit_count() and validator(items):
            best = candidate
    return best


def _mask_items(n: int, mask: int) -> list[int]:
    return [i + 1 for i in range(n) if (mask >> i) & 1]


# ======================================================================================
# V1: midpoint erosion
# ======================================================================================
def midpoint_erosion_sets(n: int) -> tuple[list[int], int]:
    """Method A: explicit set arithmetic; delete every midpoint of a 3-AP, simultaneously."""
    current = set(range(1, n + 1))
    rounds = 0
    while True:
        doomed: set[int] = set()
        for b in current:
            for a in current:
                if a == b:
                    continue
                if 2 * b - a in current:
                    doomed.add(b)
                    break
        if not doomed:
            return sorted(current), rounds
        current -= doomed
        rounds += 1


def midpoint_erosion_bits(n: int) -> tuple[list[int], int]:
    """Method B: bitmask arithmetic; enumerate the surviving endpoint pairs instead."""
    mask = (1 << n) - 1
    rounds = 0
    while True:
        doomed = 0
        for a in range(1, n + 1):
            if not (mask >> (a - 1)) & 1:
                continue
            for c in range(a + 2, n + 1, 2):
                if not (mask >> (c - 1)) & 1:
                    continue
                mid = (a + c) // 2
                if (mask >> (mid - 1)) & 1:
                    doomed |= 1 << (mid - 1)
        if not doomed:
            return _mask_items(n, mask), rounds
        mask &= ~doomed
        rounds += 1

# ======================================================================================
# V2: gap sequence
# ======================================================================================
def _gap_set_ok(gapmask: int, g: int) -> bool:
    """True iff adding the gap value g keeps the gap-value set free of 3-term APs.

    The old gap set is assumed 3-AP-free, so any new progression must contain g.
    """
    if gapmask == 0:
        return True
    m = gapmask
    while m:
        u = (m & -m).bit_length()  # value u lives in bit u-1
        m &= m - 1
        # g is the middle element of the progression
        other = 2 * g - u
        if u != g and other >= 1 and (gapmask >> (other - 1)) & 1:
            return False
        # g is the smallest element: g + v = 2u
        if u > g:
            v = 2 * u - g
            if v >= 1 and (gapmask >> (v - 1)) & 1:
                return False
        # g is the largest element: u + g = 2v
        if u < g and (u + g) % 2 == 0:
            v = (u + g) // 2
            if (gapmask >> (v - 1)) & 1:
                return False
    return True


def max_gap_sequence_bnb(n: int) -> tuple[int, list[int]]:
    """Method A: branch and bound tracking the set of consecutive gap values."""
    bad = bad_pair_matrix(n, ap_triples(n))
    full = (1 << n) - 1
    best_mask = _valid_seed(n, bad, lambda items: is_ap_free(items) and is_gap_sequence_free(items))
    best_size = best_mask.bit_count()

    def dfs(idx: int, cur: int, size: int, ban: int, gapmask: int, last: int) -> None:
        nonlocal best_mask, best_size
        if size > best_size:
            best_size = size
            best_mask = cur
        if idx >= n:
            return
        avail = full & ~((1 << idx) - 1) & ~ban
        if size + avail.bit_count() <= best_size:
            return
        nxt = (avail & -avail).bit_length() - 1
        if cur == 0:
            dfs(nxt + 1, cur | (1 << nxt), size + 1, ban, 0, nxt)
        else:
            gap = nxt - last
            if _gap_set_ok(gapmask, gap):
                new_ban = ban
                m = cur
                while m:
                    x = (m & -m).bit_length() - 1
                    new_ban |= bad[x][nxt]
                    m &= m - 1
                dfs(nxt + 1, cur | (1 << nxt), size + 1, new_ban,
                    gapmask | (1 << (gap - 1)), nxt)
        dfs(nxt + 1, cur, size, ban, gapmask, last)

    dfs(0, 0, 0, 0, 0, 0)
    return best_size, _mask_items(n, best_mask)


def milp_max_gap_sequence(n: int) -> tuple[int, list[int]]:
    """Method B: HiGHS integer program with explicit consecutive-pair indicators.

    z[i,d] = 1 iff i and i+d are both in A and nothing lies between them;
    y[d] = 1 iff the gap value d occurs among the consecutive gaps of A.
    """
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    z: dict[tuple[int, int], int] = {}
    for d in range(1, n):
        for i in range(1, n - d + 1):
            z[(i, d)] = lp.var(f"z{i}_{d}")
    y = {d: lp.var(f"y{d}") for d in range(1, n)}
    for a, b, c in ap_triples(n):
        lp.add_row({x[a - 1]: 1.0, x[b - 1]: 1.0, x[c - 1]: 1.0}, -INF, 2.0)
    for (i, d), zi in z.items():
        lp.add_row({zi: 1.0, x[i - 1]: -1.0}, -INF, 0.0)
        lp.add_row({zi: 1.0, x[i + d - 1]: -1.0}, -INF, 0.0)
        row = {zi: 1.0, x[i - 1]: -1.0, x[i + d - 1]: -1.0}
        for k in range(i + 1, i + d):
            lp.add_row({zi: 1.0, x[k - 1]: 1.0}, -INF, 1.0)
            row[x[k - 1]] = row.get(x[k - 1], 0.0) + 1.0
        lp.add_row(row, -1.0, INF)
    for d in range(1, n):
        yd = y[d]
        for i in range(1, n - d + 1):
            lp.add_row({yd: 1.0, z[(i, d)]: -1.0}, 0.0, INF)
        row = {yd: 1.0}
        for i in range(1, n - d + 1):
            row[z[(i, d)]] = row.get(z[(i, d)], 0.0) - 1.0
        lp.add_row(row, -INF, 0.0)
    for d1, d2, d3 in gap_value_aps(n - 1):
        lp.add_row({y[d1]: 1.0, y[d2]: 1.0, y[d3]: 1.0}, -INF, 2.0)
    lp.set_objective({x[i]: -1.0 for i in range(n)})
    obj, values = lp.solve()
    return -int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]

# ======================================================================================
# V3: bounded gap
# ======================================================================================
def max_bounded_gap_bnb(n: int, g: int) -> tuple[int, list[int]]:
    """Method A: branch and bound where the next chosen element may not exceed last + g."""
    bad = bad_pair_matrix(n, ap_triples(n))
    full = (1 << n) - 1
    best_mask = _valid_seed(n, bad, lambda items: is_ap_free(items) and has_bounded_gap(items, g))
    best_size = best_mask.bit_count()

    def dfs(idx: int, cur: int, size: int, ban: int, limit: int) -> None:
        nonlocal best_mask, best_size
        if size > best_size:
            best_size = size
            best_mask = cur
        if idx > limit:
            return
        # The limit caps the *next* chosen element only, so the admissible
        # bound must count every still available position, not just those <= limit.
        avail_all = full & ~((1 << idx) - 1) & ~ban
        if size + avail_all.bit_count() <= best_size:
            return
        avail = avail_all & ((1 << (limit + 1)) - 1)
        if not avail:
            return
        nxt = (avail & -avail).bit_length() - 1
        new_ban = ban
        m = cur
        while m:
            x = (m & -m).bit_length() - 1
            new_ban |= bad[x][nxt]
            m &= m - 1
        dfs(nxt + 1, cur | (1 << nxt), size + 1, new_ban, min(n - 1, nxt + g))
        dfs(nxt + 1, cur, size, ban, limit)

    dfs(0, 0, 0, 0, n - 1)
    return best_size, _mask_items(n, best_mask)


def milp_max_bounded_gap(n: int, g: int) -> tuple[int, list[int]]:
    """Method B: two elements more than g apart may not be consecutive."""
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    for a, b, c in ap_triples(n):
        lp.add_row({x[a - 1]: 1.0, x[b - 1]: 1.0, x[c - 1]: 1.0}, -INF, 2.0)
    for i in range(1, n + 1):
        for j in range(i + g + 1, n + 1):
            row = {x[i - 1]: 1.0, x[j - 1]: 1.0}
            for k in range(i + 1, j):
                row[x[k - 1]] = row.get(x[k - 1], 0.0) - 1.0
            lp.add_row(row, -INF, 1.0)
    lp.set_objective({x[i]: -1.0 for i in range(n)})
    obj, values = lp.solve()
    return -int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]


# ======================================================================================
# V5: twin (two disjoint 3-AP-free colours)
# ======================================================================================
def twin_disjoint_bnb(n: int, mode: str) -> tuple[int, list[int], list[int]]:
    """Method A: two-colour branch and bound.  mode is "sum" or "min"."""
    bad = bad_pair_matrix(n, ap_triples(n))
    full = (1 << n) - 1
    seed = _greedy_degree(n, bad)
    best_value = seed.bit_count() if mode == "sum" else 0
    best_r = seed
    best_b = 0

    def dfs(idx: int, red: int, blue: int, ban_r: int, ban_b: int) -> None:
        nonlocal best_value, best_r, best_b
        r_count = red.bit_count()
        b_count = blue.bit_count()
        value = r_count + b_count if mode == "sum" else min(r_count, b_count)
        if value > best_value:
            best_value = value
            best_r = red
            best_b = blue
        if idx >= n:
            return
        suffix = full & ~((1 << idx) - 1)
        avail_r = suffix & ~ban_r
        avail_b = suffix & ~ban_b
        avail = avail_r | avail_b
        if mode == "sum":
            bound = r_count + b_count + avail.bit_count()
        else:
            bound = min(r_count + avail_r.bit_count(), b_count + avail_b.bit_count())
        if bound <= best_value or avail == 0:
            return
        nxt = (avail & -avail).bit_length() - 1
        if not (ban_r >> nxt) & 1:
            new_ban_r = ban_r
            m = red
            while m:
                x = (m & -m).bit_length() - 1
                new_ban_r |= bad[x][nxt]
                m &= m - 1
            dfs(nxt + 1, red | (1 << nxt), blue, new_ban_r, ban_b)
        if not (ban_b >> nxt) & 1:
            new_ban_b = ban_b
            m = blue
            while m:
                x = (m & -m).bit_length() - 1
                new_ban_b |= bad[x][nxt]
                m &= m - 1
            dfs(nxt + 1, red, blue | (1 << nxt), ban_r, new_ban_b)
        dfs(nxt + 1, red, blue, ban_r, ban_b)

    dfs(0, 0, 0, 0, 0)
    return best_value, _mask_items(n, best_r), _mask_items(n, best_b)


def milp_twin_disjoint(n: int, mode: str) -> tuple[int, list[int], list[int]]:
    """Method B: HiGHS integer program with one colour variable per element."""
    lp = LinearProgram()
    red = [lp.var(f"r{i}") for i in range(1, n + 1)]
    blue = [lp.var(f"b{i}") for i in range(1, n + 1)]
    for i in range(n):
        lp.add_row({red[i]: 1.0, blue[i]: 1.0}, -INF, 1.0)
    for a, b, c in ap_triples(n):
        lp.add_row({red[a - 1]: 1.0, red[b - 1]: 1.0, red[c - 1]: 1.0}, -INF, 2.0)
        lp.add_row({blue[a - 1]: 1.0, blue[b - 1]: 1.0, blue[c - 1]: 1.0}, -INF, 2.0)
    if mode == "sum":
        objective: dict[int, float] = {}
        for i in range(n):
            objective[red[i]] = -1.0
            objective[blue[i]] = -1.0
        lp.set_objective(objective)
    else:
        t = lp.var("t", 0.0, float(n))
        row_t = {t: 1.0}
        for i in range(n):
            row_t[red[i]] = -1.0
        lp.add_row(row_t, -INF, 0.0)
        row_t = {t: 1.0}
        for i in range(n):
            row_t[blue[i]] = -1.0
        lp.add_row(row_t, -INF, 0.0)
        lp.set_objective({t: -1.0})
    obj, values = lp.solve()
    red_items = [i + 1 for i in range(n) if values[red[i]]]
    blue_items = [i + 1 for i in range(n) if values[blue[i]]]
    if mode == "sum":
        return -int(round(obj)), red_items, blue_items
    return -int(round(obj)), red_items, blue_items

# ======================================================================================
# V7: parity locked
# ======================================================================================
def max_parity_locked_bnb(n: int) -> tuple[int, list[int]]:
    """Method A: branch and bound with an odd/even balance test at every node."""
    bad = bad_pair_matrix(n, ap_triples(n))
    full = (1 << n) - 1
    odd_mask = 0
    for i in range(n):
        if (i + 1) % 2 == 1:
            odd_mask |= 1 << i
    even_mask = full & ~odd_mask
    best_m = 0
    best_mask = 0

    def dfs(idx: int, cur: int, odds: int, evens: int, ban: int) -> None:
        nonlocal best_m, best_mask
        if odds == evens and odds > best_m:
            best_m = odds
            best_mask = cur
        if idx >= n:
            return
        avail = full & ~((1 << idx) - 1) & ~ban
        max_odd = odds + (avail & odd_mask).bit_count()
        max_even = evens + (avail & even_mask).bit_count()
        if min(max_odd, max_even) <= best_m:
            return
        nxt = (avail & -avail).bit_length() - 1
        new_ban = ban
        m = cur
        while m:
            x = (m & -m).bit_length() - 1
            new_ban |= bad[x][nxt]
            m &= m - 1
        is_odd = (nxt + 1) % 2 == 1
        dfs(nxt + 1, cur | (1 << nxt), odds + int(is_odd), evens + int(not is_odd), new_ban)
        dfs(nxt + 1, cur, odds, evens, ban)

    dfs(0, 0, 0, 0, 0)
    return 2 * best_m, _mask_items(n, best_mask)


def milp_max_parity_locked(n: int) -> tuple[int, list[int]]:
    """Method B: HiGHS integer program with an equality row |A & evens| = |A & odds|."""
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    for a, b, c in ap_triples(n):
        lp.add_row({x[a - 1]: 1.0, x[b - 1]: 1.0, x[c - 1]: 1.0}, -INF, 2.0)
    row: dict[int, float] = {}
    for i in range(n):
        row[x[i]] = row.get(x[i], 0.0) + (1.0 if (i + 1) % 2 == 0 else -1.0)
    lp.add_row(row, 0.0, 0.0)
    lp.set_objective({x[i]: -1.0 for i in range(n)})
    obj, values = lp.solve()
    return -int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]


# ======================================================================================
# V8: modular
# ======================================================================================
def modular_max_enumeration(n: int, p: int) -> tuple[int, list[int]]:
    """Method A: enumerate every 3-AP-free subset of Z_p and count the elements it admits."""
    counts = [0] * p
    for value in range(1, n + 1):
        counts[value % p] += 1
    triples = modular_ap_triples(p)
    best_weight = 0
    best_residues: list[int] = []
    for mask in range(1 << p):
        admissible = True
        for r1, r2, r3 in triples:
            if (mask >> r1) & 1 and (mask >> r2) & 1 and (mask >> r3) & 1:
                admissible = False
                break
        if not admissible:
            continue
        weight = sum(counts[r] for r in range(p) if (mask >> r) & 1)
        if weight > best_weight:
            best_weight = weight
            best_residues = [r for r in range(p) if (mask >> r) & 1]
    witness = [value for value in range(1, n + 1) if value % p in best_residues]
    return best_weight, witness


def milp_max_modular(n: int, p: int) -> tuple[int, list[int]]:
    """Method B: HiGHS integer program with residue indicators."""
    lp = LinearProgram()
    x = [lp.var(f"x{i}") for i in range(1, n + 1)]
    y = [lp.var(f"y{r}") for r in range(p)]
    for i in range(n):
        lp.add_row({x[i]: 1.0, y[i % p]: -1.0}, -INF, 0.0)
    for r1, r2, r3 in modular_ap_triples(p):
        lp.add_row({y[r1]: 1.0, y[r2]: 1.0, y[r3]: 1.0}, -INF, 2.0)
    lp.set_objective({x[i]: -1.0 for i in range(n)})
    obj, values = lp.solve()
    return -int(round(obj)), [i + 1 for i in range(n) if values[x[i]]]

# ======================================================================================
# variant registry: one entry per computed series
# ======================================================================================
@dataclass
class VariantOutcome:
    """Result of one method on one instance: the optimum, a witness and extra data."""

    value: int
    witness: dict[str, list[int]] = field(default_factory=dict)
    extra: dict[str, int] = field(default_factory=dict)


Method = Callable[[int], "VariantOutcome"]
Checker = Callable[[int, "VariantOutcome"], bool]


@dataclass(frozen=True)
class Series:
    """One computed series: a named variant, its two methods and its checker."""

    variant: str
    label: str
    method_a: Method
    method_b: Method
    checker: Checker
    n_max: int = 60
    description: str = ""
    method_a_name: str = "method A: pure-Python branch and bound"
    method_b_name: str = "method B: HiGHS MILP via scipy.optimize.milp"


def _out(value: int, witness: dict[str, list[int]] | None = None, **extra: int) -> VariantOutcome:
    return VariantOutcome(value=value, witness=witness or {}, extra=dict(extra))


def _standard_r3(n: int) -> VariantOutcome:
    size, items = max_independent_bnb(n, ap_triples(n))
    return _out(size, {"A": items})


def _standard_r3_milp(n: int) -> VariantOutcome:
    size, items = milp_max_independent(n, ap_triples(n))
    return _out(size, {"A": items})


def _v1_a(n: int) -> VariantOutcome:
    items, rounds = midpoint_erosion_sets(n)
    return _out(len(items), {"A": items}, rounds=rounds)


def _v1_b(n: int) -> VariantOutcome:
    items, rounds = midpoint_erosion_bits(n)
    return _out(len(items), {"A": items}, rounds=rounds)


def _v2_a(n: int) -> VariantOutcome:
    size, items = max_gap_sequence_bnb(n)
    return _out(size, {"A": items})


def _v2_b(n: int) -> VariantOutcome:
    size, items = milp_max_gap_sequence(n)
    return _out(size, {"A": items})


def _v3_a(g: int) -> Method:
    def run(n: int) -> VariantOutcome:
        size, items = max_bounded_gap_bnb(n, g)
        return _out(size, {"A": items}, g=g)
    return run


def _v3_b(g: int) -> Method:
    def run(n: int) -> VariantOutcome:
        size, items = milp_max_bounded_gap(n, g)
        return _out(size, {"A": items}, g=g)
    return run


def _v4_a(n: int) -> VariantOutcome:
    size, items = max_independent_bnb(n, xor_triples(n))
    return _out(size, {"A": items})


def _v4_b(n: int) -> VariantOutcome:
    size, items = milp_max_independent(n, xor_triples(n))
    return _out(size, {"A": items})


def _v5_a(mode: str) -> Method:
    def run(n: int) -> VariantOutcome:
        value, red, blue = twin_disjoint_bnb(n, mode)
        return _out(value, {"R": red, "B": blue}, mode=1 if mode == "sum" else 2)
    return run


def _v5_b(mode: str) -> Method:
    def run(n: int) -> VariantOutcome:
        value, red, blue = milp_twin_disjoint(n, mode)
        return _out(value, {"R": red, "B": blue}, mode=1 if mode == "sum" else 2)
    return run


def _v6b_a(n: int) -> VariantOutcome:
    size, items = min_maximal_independent(n, ap_triples(n))
    return _out(size, {"A": items})


def _v6b_b(n: int) -> VariantOutcome:
    size, items = milp_min_maximal(n, ap_triples(n))
    return _out(size, {"A": items})


def _v7_a(n: int) -> VariantOutcome:
    size, items = max_parity_locked_bnb(n)
    return _out(size, {"A": items})


def _v7_b(n: int) -> VariantOutcome:
    size, items = milp_max_parity_locked(n)
    return _out(size, {"A": items})


def _v8_a(p: int) -> Method:
    def run(n: int) -> VariantOutcome:
        size, items = modular_max_enumeration(n, p)
        return _out(size, {"A": items}, p=p)
    return run


def _v8_b(p: int) -> Method:
    def run(n: int) -> VariantOutcome:
        size, items = milp_max_modular(n, p)
        return _out(size, {"A": items}, p=p)
    return run


def _v9_a(n: int) -> VariantOutcome:
    size, items = max_independent_bnb(n, klein_bottle_triples(n))
    return _out(size, {"A": items})


def _v9_b(n: int) -> VariantOutcome:
    size, items = milp_max_independent(n, klein_bottle_triples(n))
    return _out(size, {"A": items})


def _v10_a(n: int) -> VariantOutcome:
    size, items = max_independent_bnb(n, ap_triples(n) + gp_triples(n))
    return _out(size, {"A": items})


def _v10_b(n: int) -> VariantOutcome:
    size, items = milp_max_independent(n, ap_triples(n) + gp_triples(n))
    return _out(size, {"A": items})

def all_maximum_independent(n: int, triples: Sequence[Triple], cap: int = 200000) -> tuple[int, list[list[int]]]:
    """Enumerate *every* maximum independent set (up to `cap` of them).

    Used for the claim analysis: it shows how the optimum is distributed over the
    individual optimal sets.
    """
    bad = bad_pair_matrix(n, triples)
    full = (1 << n) - 1
    target, _ = max_independent_bnb(n, triples)
    found: list[int] = []

    def dfs(idx: int, cur: int, size: int, ban: int) -> None:
        if len(found) >= cap:
            return
        if size == target:
            found.append(cur)
            return
        if idx >= n:
            return
        avail = full & ~((1 << idx) - 1) & ~ban
        if size + avail.bit_count() < target:
            return
        if not avail:
            return
        nxt = (avail & -avail).bit_length() - 1
        new_ban = ban
        m = cur
        while m:
            x = (m & -m).bit_length() - 1
            new_ban |= bad[x][nxt]
            m &= m - 1
        dfs(nxt + 1, cur | (1 << nxt), size + 1, new_ban)
        dfs(nxt + 1, cur, size, ban)

    dfs(0, 0, 0, 0)
    return target, [_mask_items(n, mask) for mask in found]


# --------------------------------------------------------------------------------------
# checkers: one per series, written directly from the definitions
# --------------------------------------------------------------------------------------
def _check_ap(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_ap_free(items)


def _check_v1(n: int, out: VariantOutcome) -> bool:
    """Replay the erosion with a third, list-based implementation and compare.

    The fixpoint of the erosion is not a maximal 3-AP-free set (adding an endpoint
    may still be possible), so the checker replays the process instead.
    """
    items = out.witness["A"]
    if len(items) != out.value or not is_ap_free(items):
        return False
    replay = list(range(1, n + 1))
    rounds = 0
    while True:
        doomed: list[int] = []
        for index, b in enumerate(replay):
            for a in replay[:index]:
                c = 2 * b - a
                if c != a and c in replay:
                    doomed.append(b)
                    break
        if not doomed:
            break
        drop = set(doomed)
        replay = [v for v in replay if v not in drop]
        rounds += 1
    return replay == items and rounds == out.extra["rounds"]


def _check_v2(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_ap_free(items) and is_gap_sequence_free(items)


def _check_v3(g: int) -> Checker:
    def check(n: int, out: VariantOutcome) -> bool:
        items = out.witness["A"]
        return len(items) == out.value and is_ap_free(items) and has_bounded_gap(items, g)
    return check


def _check_v4(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_xor_free(items)


def _check_v5(mode: str) -> Checker:
    def check(n: int, out: VariantOutcome) -> bool:
        red = out.witness["R"]
        blue = out.witness["B"]
        if set(red) & set(blue):
            return False
        if not is_ap_free(red) or not is_ap_free(blue):
            return False
        if mode == "sum":
            return len(red) + len(blue) == out.value
        return min(len(red), len(blue)) == out.value
    return check


def _check_v6a(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_ap_free(items) and is_maximal_ap_free(items, n)


def _check_v6b(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_maximal_ap_free(items, n)


def _check_v7(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_parity_locked(items)


def _check_v8(p: int) -> Checker:
    def check(n: int, out: VariantOutcome) -> bool:
        items = out.witness["A"]
        return len(items) == out.value and is_modular_free(items, p)
    return check


def _check_v9(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_klein_free(items, n)


def _check_v10(n: int, out: VariantOutcome) -> bool:
    items = out.witness["A"]
    return len(items) == out.value and is_amgm_free(items)


# --------------------------------------------------------------------------------------
# the series actually computed
# --------------------------------------------------------------------------------------
def build_series() -> list[Series]:
    """The full list of computed series with their two methods and their checker."""
    series: list[Series] = []
    series.append(Series("r3_standard", "r_3(N)", _standard_r3, _standard_r3_milp, _check_ap, 60,
                        "maximum size of a 3-AP-free subset of [N]"))
    series.append(Series("v1_midpoint_erosion", "V1", _v1_a, _v1_b, _check_v1, 60,
                        "simultaneous deletion of every 3-AP midpoint until a fixpoint"))
    series.append(Series("v2_gap_sequence", "V2", _v2_a, _v2_b, _check_v2, 32,
                        "3-AP-free with a 3-AP-free set of consecutive gap values"))
    for g in (1, 2, 3, 5, 10):
        series.append(Series("v3_bounded_gap", f"V3 G={g}", _v3_a(g), _v3_b(g), _check_v3(g), 60,
                            f"3-AP-free with every consecutive gap at most {g}"))
    series.append(Series("v4_carryless_xor", "V4", _v4_a, _v4_b, _check_v4, 60,
                        "no pairwise distinct a, b, c with a XOR c == 2b"))
    series.append(Series("v5_twin_disjoint", "V5 sum", _v5_a("sum"), _v5_b("sum"),
                        _check_v5("sum"), 26, "max |R| + |B| over disjoint 3-AP-free R, B"))
    series.append(Series("v5_twin_disjoint", "V5 min", _v5_a("min"), _v5_b("min"),
                        _check_v5("min"), 26, "max min(|R|, |B|) over disjoint 3-AP-free R, B"))
    # V6a is mathematically identical to r_3(N): a maximum 3-AP-free set is maximal,
    # so the maximum over maximal sets equals the maximum over all 3-AP-free sets.
    series.append(Series("v6_maximal_vs_max", "V6a max maximal", _standard_r3, _standard_r3_milp,
                        _check_v6a, 60, "maximum size of a maximal 3-AP-free set"))
    series.append(Series("v6_maximal_vs_max", "V6b min maximal", _v6b_a, _v6b_b, _check_v6b, 26,
                        "minimum size of a maximal (saturated) 3-AP-free set"))
    series.append(Series("v7_parity_locked", "V7", _v7_a, _v7_b, _check_v7, 60,
                        "3-AP-free with as many even as odd elements"))
    for prime in (3, 5, 7, 11, 13):
        series.append(Series("v8_modular", f"V8 p={prime}", _v8_a(prime), _v8_b(prime),
                            _check_v8(prime), 60, f"no 3-AP modulo {prime}"))
    series.append(Series("v9_klein_bottle", "V9", _v9_a, _v9_b, _check_v9, 60,
                        "no standard and no reflection-wrapped 3-term progression"))
    series.append(Series("v10_amgm", "V10", _v10_a, _v10_b, _check_v10, 60,
                        "no a + c == 2b and no a * c == b^2"))
    return series

# ======================================================================================
# claim evaluation
# ======================================================================================
CLAIM1_KLEIN_SEQUENCE = [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8]
CLAIM1_STANDARD_WITNESS_20 = [1, 2, 4, 5, 10, 11, 13, 14, 20]


def reflection_progression(a: Iterable[int], n: int) -> list[int] | None:
    """A reflection-wrapped progression (x, y, z) with x + z + 2y == 2N + 2, or None."""
    items = sorted(set(a))
    present = set(items)
    for x in items:
        for z in items:
            if x >= z:
                continue
            rest = 2 * n + 2 - x - z
            if rest > 0 and rest % 2 == 0:
                y = rest // 2
                if 1 <= y <= n and y in present and y != x and y != z:
                    return [x, y, z]
    return None


def reflection_progressions(a: Iterable[int], n: int) -> list[list[int]]:
    """Every reflection-wrapped progression (x, y, z) with x + z + 2y == 2N + 2.

    The source dossier singles out one triple per claim.  The set is larger, and the
    transcript's own (10, 14, 20) is degenerate because its midpoint equals an
    endpoint.  This helper enumerates the non-degenerate ones in sorted order.
    """
    items = sorted(set(a))
    present = set(items)
    found: list[list[int]] = []
    for x in items:
        for z in items:
            if x >= z:
                continue
            rest = 2 * n + 2 - x - z
            if rest > 0 and rest % 2 == 0:
                y = rest // 2
                if 1 <= y <= n and y in present and y != x and y != z:
                    found.append([x, y, z])
    return found


def evaluate_claims(r3: dict[int, int], klein: dict[int, int]) -> dict[str, dict[str, object]]:
    """Decide CLAIM-1, CLAIM-2 and CLAIM-3 from the computed tables alone."""
    kb = [klein[n] for n in range(1, 23)]
    listed = CLAIM1_KLEIN_SEQUENCE
    prefix_ok = kb[: len(listed)] == listed
    complete = kb == listed
    witness = CLAIM1_STANDARD_WITNESS_20
    claim1: dict[str, object] = {
        "verdict": "TRUE" if complete else ("PARTIAL" if prefix_ok else "FALSE"),
        "claim": "the klein-bottle sequence for N = 1..22 is 1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8,8,8,8"
                 " and at N = 20 it is 8 while the standard r_3(20) is 9",
        "computed_klein_bottle_1_to_22": kb,
        "listed_in_dossier": listed,
        "listed_length": len(listed),
        "stated_range_length": 22,
        "listed_equals_computed_for_N_1_to_19": prefix_ok,
        "values_needed_to_complete_the_range": kb[len(listed):],
        "klein_bottle_at_20": klein.get(20),
        "standard_r3_at_20": r3.get(20),
        "comparison_8_vs_9_holds": klein.get(20) == 8 and r3.get(20) == 9,
        "named_witness": witness,
        "named_witness_size": len(witness),
        "named_witness_is_3ap_free": is_ap_free(witness),
        "note": "The 19 numbers listed by the dossier are exactly r3_KB(1..19); the dossier labels"
               " the range as 1..22, so the list is three entries short and the three missing"
               " values (N = 20, 21, 22) are all 8.",
    }
    computed_r3 = [r3[n] for n in range(1, 20)]
    claim2: dict[str, object] = {
        "verdict": "TRUE" if computed_r3 == listed else "FALSE",
        "claim": "the standard r_3(N) for N = 1..19 equals 1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8,8,8,8",
        "computed_r3_1_to_19": computed_r3,
        "listed_in_dossier": listed,
        "agreement": computed_r3 == listed,
    }
    n = 20
    target, optimum_sets = all_maximum_independent(n, ap_triples(n))
    kb_free = [s for s in optimum_sets if is_klein_free(s, n)]
    symmetric = [s for s in optimum_sets if set(s) == {n + 1 - v for v in s}]
    symmetric_kb_free = [s for s in symmetric if is_klein_free(s, n)]
    refl = reflection_progression(witness, n)
    claim3: dict[str, object] = {
        "verdict": "TRUE" if refl is not None else "FALSE",
        "claim": "every palindromic optimal set self-destructs under Klein-bottle wrapping",
        "testable_core": "the standard r_3(20) = 9 witness {1,2,4,5,10,11,13,14,20} is klein-bottle-free?",
        "named_witness": witness,
        "named_witness_is_klein_bottle_free": refl is None,
        "reflection_progression_found": refl,
        "reflection_identity": "x + z + 2y = 2N + 2 = 42 at N = 20",
        "optimum_size_at_20": target,
        "number_of_optimal_sets_at_20": len(optimum_sets),
        "number_of_optimal_sets_klein_bottle_free": len(kb_free),
        "number_of_reflection_symmetric_optimal_sets": len(symmetric),
        "number_of_symmetric_optimal_sets_klein_bottle_free": len(symmetric_kb_free),
        "note": "The dossier word \"palindromic\" is undefined; the decidable core is that the named"
               " optimal witness contains the reflection progression (2, 10, 20).  The witness is"
               " itself not reflection-symmetric, and no optimal 9-set of [20] is klein-bottle-free.",
    }
    return {"CLAIM-1": claim1, "CLAIM-2": claim2, "CLAIM-3": claim3}
