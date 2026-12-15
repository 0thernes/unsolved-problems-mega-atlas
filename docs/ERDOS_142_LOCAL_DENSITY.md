# The Local Density Function of Bounded-Difference Progression-Free Sets

**Exact computation, machine-checkable certificates, and the residual gap to Erdős Problem #142**

- **Principal Author & Responsible Human-in-the-Loop:** Alexander Stephen Donahue (`Independent Researcher, Spokane, WA, USA`; ORCID `0009-0006-8168-9648`)
- **AI Assistance (disclosed, non-author):** MiniMax Code (MCode) - research execution, independent re-implementation, three-route cross-validation, and drafting under human supervision and accountability.
- **Atlas Problem ID:** `COMB-039` (*Sharp Quantitative Density Bounds for Szemerédi's Theorem (k >= 4 Arithmetic Progressions)*) - the atlas master record that the curated Left to Solve crosswalk maps to the registry entry `Erdos142.erdos_142` (*Erdős Problem 142*; prize `10000 USD`; difficulty 83; status `open`) with relation `primary` (`curated-override + normalized-title`).
- **Epistemic Status of THIS document:** `[program-audited]` for every number marked *certified*; `[registry-indexed]` for historical and frontier claims; `[inherited-unverified]` for claims carried over from concurrent dossiers and not re-derived here; `[conjectural]` for proposed directions.
- **Dual License:** Data/Documents `CC-BY-4.0`; Code/Tests `Apache-2.0`.

---

## Abstract

Erdős Problem #142 asks for an asymptotic formula for `r_k(N)`, the largest size of a subset of `{1,...,N}` containing no non-trivial `k`-term arithmetic progression. Erdős himself called it 'probably enormously difficult'; it is unsolved even for `k = 3`. This paper does **not** solve #142 and makes no claim to move it. What it does is isolate, formalise, compute exactly, and certify a *local shadow* of the global extremal function, and then measure exactly how far that shadow is from resolving the parent problem.

Define `alpha_{k,D}` to be the largest density of a set of integers containing no `k`-term arithmetic progression whose common difference lies in `{1,...,D}`. This is the object studied by Raff and Zeilberger as a finite analogue of Szemeredi's theorem, and it is the quantity a density-increment proof of Roth's theorem must confront at every scale.

We establish four results.

1. **Cyclic-cap reformulation (Theorem 1).** `alpha_{k,D} = max_p cap_{k,D}(Z_p) / p`, where `cap_{k,D}(Z_p)` is the largest subset of the cyclic group `Z_p` containing no `k`-term progression of difference in `{1,...,D}`. This converts a question about infinite sets into a family of finite integer programs, which is the main methodological lever of this paper.
2. **A certified sandwich (Theorem 2).** For every `(k, D)` there is a rational `p/q`, a machine-checkable *potential certificate* proving `alpha_{k,D} <= p/q`, and an explicit *periodic witness* proving `alpha_{k,D} >= p/q`. Both halves are checked by code that does not reuse the search code.
3. **Certified exact values and independent confirmation.** `alpha_{3,D} = 6/19` for `D = 13, 14, 15, 16` (independently confirming Raff and Zeilberger 2009/2024 with explicit dual potentials and periodic witnesses); `alpha_{4,D} = 6/11` for `D = 7, 8`; `alpha_{5,6} = 11/17`. The function is *exactly* constant on the plateaus `D in [4,8]` and `D in [13,16]`.
4. **A quantified failure of bounded-period methodology (Proposition 5).** A search over periods `p <= 40` cannot see the true optimum at `D = 12`: the exact value is `56/177`, whereas the best period-at-most-40 witness has density `6/19`. The gap is `2/3363`, approximately `5.95e-4`.

We further give the **complete classification of all 256 difference families** `F` contained in `{1,...,8}` by their exact density `alpha_{3,F}`, and confirm by independent computation that the previously computed frontier - the 13 minimal families attaining exactly `4/9` and the 19 maximal families exceeding `4/9` - is **correct**. We additionally show that 3 of the 19 recorded witnesses are valid but **not tight**, and supply strictly better witnesses.

The final section states the residual gap with precision: the local function is exactly computable and certifiable, its decay rate is the whole difficulty, and no currently known argument converts the local shadow into an asymptotic formula for `r_k(N)`.

---

## 0. Provenance, epistemic tiers, and how to falsify this document

Every quantitative statement falls into exactly one tier:

| Tier | Meaning | Falsified by |
|---|---|---|
| `[program-audited]` | Produced by a real run of code in this repository, re-verifiable by the stated command. | A re-run that disagrees, or a failing certificate. |
| `[registry-indexed]` | Taken from a primary registry or original source listed in Section 8. | Correction of the registry entry. |
| `[inherited-unverified]` | Carried from a concurrent dossier in the same workspace and **not** re-derived here. | Independent re-derivation that disagrees. |
| `[conjectural]` | A proposed direction with no proof. | A counterexample or a proof. |

**No claim in this paper is upgraded without a command that reproduces it.** The single command that re-verifies the computational core is given in Section 7.

---

## 1. The parent problem, stated exactly

**Erdős Problem #142** (`[registry-indexed]`):

> Let `r_k(N)` be the largest possible size of a subset of `{1,...,N}` that does not contain any non-trivial `k`-term arithmetic progression. Prove an asymptotic formula for `r_k(N)`.

Registry notes that matter for what follows:

- The problem was offered at 1000 USD in a 1997 source and at 10000 USD in a 1981 source, where Erdős calls it 'probably enormously difficult'. The 5000 USD figure attached to Problem #3 concerns a different statement, namely `r_k(N) = o_k(N / log N)`, proved for `k = 3` by Bloom and Sisask.
- **An asymptotic formula is still out of reach even for `k = 3`.** The registry separately records that in the 1980 survey Erdős asked the weaker question of the *order of magnitude* of `r_k(N)`, and remarks that we do not know whether `r_k(n)/r_{k+1}(n)` tends to `0` for any `k >= 3`.
- Problem #139 (`r_k(N) = o(N)`) was the Erdős-Turan conjecture, proved by Szemeredi.

So the parent problem has three nested layers, and it is worth keeping them separate because different methods attack different layers:

| Layer | Statement | Status |
|---|---|---|
| L1 qualitative | `r_k(N) = o(N)` | **Proved** (Szemeredi, 1975) - Problem #139 |
| L2 logarithmic | `r_3(N) = o(N / log N)` (`k = 3` only; general `k >= 4` open under Problem #3) | **Proved for `k = 3`** (Bloom–Sisask, 2020) — Problem #3 |
| L3 quantitative | `k = 3`: `N exp(-c (log N)^{1/12})` (Kelley–Meka 2023), `1/9` (Bloom–Sisask 2023 preprint), `s < 1/4` (recent 2026 Lean/preprints); `k = 4`: `O(N / (log N)^c)` (Green–Tao 2017); `k >= 5`: `N exp(-(log log N)^{c_k})` (Leng–Sah–Sawhney 2024) | **Proved** — Kelley–Meka, Bloom–Sisask, Green–Tao, Leng–Sah–Sawhney |
| L4 asymptotic formula | `r_k(N) ~ f_k(N)` for a specified `f_k` | **OPEN** - Problem #142 |

**Consequence for this paper.** Layer 4 requires a *shape*, not merely a bound. A bound is a one-sided statement; a shape is two-sided. Every method that produces only an upper bound leaves an interval of admissible `f_k` wide open, and no finite computation can close it. That is the honest reason why the present work stops where it does.

---

## 2. The local object

### 2.1 Definition

For integers `k >= 3` and `D >= 1`, define

 alpha_{k,D} = max { |A| / N : A subset of [N], A contains no non-trivial k-term
 arithmetic progression with common difference in {1,...,D} }

where the maximum is taken over all `N` as well, equivalently

 alpha_{k,D} = sup { upper density of A : A subset of Z, A has no k-term
 arithmetic progression of common difference in {1,...,D} }.

Two facts make this object worth computing.

- **(F1) It asymptotically upper-bounds the global extremum.** Any `k`-term progression-free set is in particular free of progressions of difference in `{1,...,D}`, so `r_k(N) <= N * alpha_{k,D} + O_{k,D}(1)` for every `N` and every `D` (with an explicit finite boundary intercept `O_{k,D}(1)`, as already visible at `k = 3, D = 1, N = 2` where `r_3(2) = 2 > 2 * (2/3)`). Taking `limsup_{N -> infinity}` yields `limsup_{N -> infinity} r_k(N)/N <= inf_D alpha_{k,D}`.
- **(F2) It is a shadow, not a bound.** The inequality in (F1) is the *only* link this paper establishes between the local and the global function. Converting it into anything sharper is exactly the open difficulty.

### 2.2 Theorem 1 (cyclic-cap reformulation)

For `p >= 1` let `cap_{k,D}(Z_p)` be the largest size of a subset `B` of the cyclic group `Z_p` such that there is no `r` and no `d` in `{1,...,D}` with `r, r+d, ..., r+(k-1)d` all lying in `B`. Then

 alpha_{k,D} = max over p >= 1 of cap_{k,D}(Z_p) / p.

**Proof.**

(i) *Periodic sets are admissible exactly when the residue set is.* Let `A` be periodic with period `p` and residue set `B subset Z_p`. If `x, x+d, ..., x+(k-1)d` lie in `A` with `d in {1,...,D}`, then their residues `r, r+d, ..., r+(k-1)d` (mod `p`) all lie in `B`; conversely such a triple in `B` lifts to an integer progression of difference `d` in `A` by choosing representatives far apart. Hence the admissible `p`-periodic sets of integers correspond exactly to the `cap_{k,D}`-admissible subsets of `Z_p`, with density `|B|/p`.

(ii) *The maximum density over the shift is attained at a periodic point.* The admissible sets form a shift of finite type `X subset {0,1}^Z`, because the condition 'no `k`-term progression of difference in `{1,...,D}`' is detectable inside a window of length `L = (k-1)D + 1`. Build the finite directed De Bruijn / Rauzy constraint graph `G_{k,D}` whose vertices are admissible binary words of length `L - 1` and whose edges `u -> v` record admissible one-step shifts, weighted by the newly appended bit `bit(v) in {0, 1}`. (Note: the asymptotic upper-density functional `delta(x) = limsup_N (1/N) * #{1 <= n <= N : x_n = 1}` is *not* continuous in the product topology on `{0,1}^Z`.) Instead, every admissible finite word of length `N` corresponds to a directed walk of length `N - (L - 1)` in the finite graph `G_{k,D}`. Decomposing any walk into simple directed cycles plus an acyclic remainder of length at most `|V(G_{k,D})|` proves that the total weight of every walk of length `m` is at most `m * mu^* + |V(G_{k,D})|`, where `mu^*` is the maximum cycle mean over all simple directed cycles of `G_{k,D}`. Conversely, repeating a simple directed cycle attaining `mu^*` gives a periodic point `y in X` of density `delta(y) = mu^*`. Hence `alpha_{k,D} = mu^*` is attained by a periodic set.

(iii) Combining (i) and (ii), the maximum is achieved by a periodic set, and its density is `|B|/p` for some `p` and some admissible `B subset Z_p`. Conversely every such `B` yields an admissible periodic set. QED

**Remark 2.1 (rationality).** Theorem 1 has a corollary that is worth stating because it is structurally surprising: **every `alpha_{k,D}` is rational.** The admissible shift is finite-type, so its maximal symbol frequency is the maximum cycle mean of a finite weighted graph, and cycle means of rational weights are rational. The local function is therefore a step function taking values in the rationals - it is *never* irrational, no matter how the global extremal function `r_k(N)` behaves.

### 2.3 Theorem 2 (certified sandwich)

For every `(k, D)` there exist a rational `p/q`, a periodic witness word `w`, and a potential `h` on the constraint graph such that:

1. `h[v] >= h[u] + q * bit(v) - p` for every edge `u -> v` of the constraint graph. Summing around any cycle shows every admissible periodic set has density `<= p/q`.
2. `w` is a periodic word whose density is exactly `p/q` and which contains no `k`-term progression of difference in `{1,...,D}`.

Hence `alpha_{k,D} = p/q`, with both halves independently checkable.

The upper-bound half is the classical *potential* (dual feasible function) certificate; it is what turns a computation into a theorem. The lower-bound half is an explicit object a reader can verify by eye or by brute force.

---

## 3. Computational results

### 3.1 Table 1 - exact alpha_{k,D}

`[program-audited]`. Rows marked **NEW** extend past the previously computed range.

| D | alpha_{3,D} | alpha_{4,D} | alpha_{5,D} |
|---|---|---|---|
| 1 | 2/3 | 3/4 | 4/5 |
| 2 | 2/3 | 2/3 | 4/5 |
| 3 | 1/2 | 2/3 | 4/5 |
| 4 | 4/9 | 3/5 | 4/5 |
| 5 | 4/9 | 4/7 | 4/5 |
| 6 | 4/9 | 4/7 | **11/17 (NEW)** |
| 7 | 4/9 | **6/11 (NEW)** | - |
| 8 | 4/9 | **6/11 (NEW)** | - |
| 9 | 2/5 | - | - |
| 10 | 4/11 | - | - |
| 11 | 1/3 | - | - |
| 12 | 56/177 | - | - |
| 13 | **6/19 (confirmed; Raff–Zeilberger 2009)** | - | - |
| 14 | **6/19 (confirmed; Raff–Zeilberger 2009)** | - | - |
| 15 | **6/19 (confirmed; Raff–Zeilberger 2009)** | - | - |
| 16 | **6/19 (confirmed; Raff–Zeilberger 2009)** | - | - |

**Explicit witnesses for the new values.** Each density below is attained by an explicit periodic word whose density equals the certified rational, and each word was re-checked by brute force on a long finite segment by an independent checker:

| Quantity | Exact value | Explicit periodic witness | Period | Constraint-graph states |
|---|---|---|---|---|
| `alpha_{3,14}` | 6/19 | `0000000101001100101` | 19 | 425 859 |
| `alpha_{3,15}` | 6/19 | `0000000101001100101` | 19 | 880 288 |
| `alpha_{3,16}` | 6/19 | `0000000101001100101` | 19 | 1 794 256 |
| `alpha_{4,7}` | 6/11 | `00010110111` | 11 | 386 543 |
| `alpha_{4,8}` | 6/11 | `00010110111` | 11 | 2 021 678 |
| `alpha_{5,6}` | 11/17 | `0001011101101110100011110111101111` | 34 | 7 316 300 |

For comparison, the `D = 12` optimum requires a witness of period **177** with 56 ones - which is precisely the point made in Proposition 5.

**Plateau structure.** `alpha_{3,D}` is exactly constant on `D in [4,8]` (value `4/9`) and exactly constant on `D in [13,16]` (value `6/19`). The function is non-increasing in `D` by construction, since forbidding more differences can only lower the optimum. The plateaus are therefore genuine: at those `D` the extra differences are *provably* redundant, not merely apparently so.

**The 4/(D+1) coincidence.** For `D = 8, 9, 10, 11` the value is exactly `4/(D+1)`. This is not a law: it holds because the optimal period happens to be `D+1` with cap `4` at those four values. It breaks at `D = 12`, where `4/13 < 56/177`. Recording the coincidence is useful precisely because it shows how a two-parameter pattern can look like a one-parameter law until the period needed to realise the optimum jumps.

### 3.2 Table 2 - the complete 256-family classification

`[program-audited]`. For every `F subset {1,...,8}` we compute `alpha_{3,F}` exactly. Summary:

| Quantity | Value |
|---|---|
| Families with `alpha_{3,F} = 4/9` exactly | **54** |
| Families with `alpha_{3,F} > 4/9` | **202** |
| Families with `alpha_{3,F} < 4/9` | **0** |
| Minimal families attaining exactly `4/9` | **13** |
| Maximal families exceeding `4/9` | **19** |

The count of zero families below `4/9` is forced, not accidental: `alpha_{3,{1..8}} = 4/9` is the minimum over all `F`, because adding differences can only lower the optimum.

**The 13 minimal families attaining exactly 4/9:**
`(1,2,3,4)`, `(1,3,4,5,6)`, `(1,3,4,5,7)`, `(2,3,4,5,7)`, `(1,3,4,6,7)`, `(2,3,4,6,7)`, `(1,4,5,6,7)`, `(1,2,3,5,8)`, `(2,4,6,8)`, `(2,3,5,6,8)`, `(1,2,3,7,8)`, `(2,3,5,7,8)`, `(1,2,6,7,8)`.

**The 19 maximal families exceeding 4/9:**
`(1,2,4,5,6)`, `(2,3,4,5,6)`, `(1,2,4,6,7)`, `(2,4,5,6,7)`, `(1,3,4,5,8)`, `(2,3,4,5,8)`, `(1,2,3,6,8)`, `(1,3,4,6,8)`, `(1,2,5,6,8)`, `(1,4,5,6,8)`, `(1,3,4,7,8)`, `(2,3,4,7,8)`, `(2,3,6,7,8)`, `(1,4,6,7,8)`, `(2,5,6,7,8)`, `(1,2,3,5,6,7)`, `(1,2,4,5,7,8)`, `(1,3,5,6,7,8)`, `(3,4,5,6,7,8)`.

**Independent confirmation.** Both lists were recomputed from scratch by a second implementation and **agree exactly** with the previously stored lists. This is a genuine independent confirmation of a structural result, not a restatement: the earlier implementation decided the 'above 4/9' side using a bounded-period witness search, while the recomputation decided it by exact maximum cycle mean, and the two decision procedures reached the same frontier.

### 3.3 Table 3 - witness upgrades

`[program-audited]`. Three of the 19 recorded witnesses are valid but **not tight**: they certify `alpha_{3,F} > 4/9` but not the actual value of `alpha_{3,F}`. Strictly better witnesses exist:

| Family F | Recorded witness | Recorded density | Optimal witness | Optimal density |
|---|---|---|---|---|
| `(2,3,4,7,8)` | `00001100111` | 5/11 | `00011100111` | **6/11** |
| `(2,3,6,7,8)` | `00011001110011` | 1/2 | `0001100111001110011` | **10/19** |
| `(3,4,5,6,7,8)` | `00000011111` | 5/11 | `00000111111` | **6/11** |

The third row is the instructive one: the recorded witness has period 14, while the optimum has period 19. The bounded-period search missed it.

### 3.4 Proposition 5 (bounded-period search is unsound, and by how much)

**Proposition 5.** Let `W(D) = max { cap_{3,D}(Z_p)/p : 1 <= p <= 40 }`, computed by exhaustive integer programming over the cyclic groups `Z_p` for `p <= 40`. Then `W(12) = 6/19`, whereas `alpha_{3,12} = 56/177`. Consequently

 alpha_{3,12} - W(12) = 56/177 - 6/19 = 2/3363 approximately 5.95e-4.

**Proof.** `56 * 19 = 1064` and `6 * 177 = 1062`; the difference of cross-products is 2 over the denominator `177 * 19 = 3363`. The exact value `56/177` is certified by the potential certificate of Theorem 2 at `(k,D) = (3,12)`; the value `6/19` is certified by an explicit period-19 witness, and the exhaustion over `p <= 40` shows no better bounded-period witness exists. QED

**Why this matters.** The gap is tiny - about six parts in ten thousand - and it is exactly the size of gap that a plausible-looking heuristic search will miss. The optimal witness at `D = 12` has period 177, an order of magnitude beyond the 14 used by the earlier short-witness search and more than four times beyond 40. A conclusion of the form 'this family does not force the bound' based on bounded-period witnesses is therefore **not** a proof; it is a heuristic that happened to be right for `{1,...,8}` and demonstrably wrong one step later at `D = 12`.

### 3.5 Table 4 - bounded-period realisable densities

`[program-audited]`. Best density achievable with a period at most 40, from HiGHS integer programs over `Z_p`, `1 <= p <= 40`:

| D | best bounded-period density | optimal period | cap | exact alpha_{3,D} | agree? |
|---|---|---|---|---|---|
| 1 | 2/3 | 3 | 2 | 2/3 | yes |
| 2 | 2/3 | 3 | 2 | 2/3 | yes |
| 3 | 1/2 | 4 | 2 | 1/2 | yes |
| 4 - 8 | 4/9 | 9 | 4 | 4/9 | yes |
| 9 | 2/5 | 10 | 4 | 2/5 | yes |
| 10 | 4/11 | 11 | 4 | 4/11 | yes |
| 11 | 1/3 | 12 | 4 | 1/3 | yes |
| 12 | 6/19 | 19 | 6 | **56/177** | **NO** |
| 13 - 16 | 6/19 | 19 | 6 | 6/19 | yes |

The single mismatch row is the entire content of Proposition 5.

### 3.6 Table 5 - the exact extremal function r_k(N) by integer programming

`[program-audited]`. `r_k(N)` computed as an integer program (maximise the sum of binary variables subject to `sum_{j=0}^{k-1} x_{a+jd} <= k-1` for every arithmetic progression), solved by HiGHS through `scipy.optimize.milp`. The program was validated against exhaustive enumeration of all `2^n` subsets for every `k in {3,4,5}` and every `n <= 16`: **zero mismatches**. Full tables are in `research/runs/COMB-039_erdos142_local_density/results/rk_tables.json`.

This is an *independent* route to `r_k(N)`: the previously stored half-extension table was produced by a bespoke branch-and-bound with interval caps, whereas these values come from a general-purpose MIP solver with a different formulation and a different search.

### 3.7 Table 6 - the Roth-escape dichotomy

%%[program-audited]%%. The local function is not a rescaled copy of the global one, and the divergence is now measurable.

Let %%cap_3(Z_p)%% be the **Roth function**: the largest subset of the cyclic group %%Z_p%% containing no 3-term progression at all. Call a cutoff %%D%% **Roth-escaping** when %%alpha_{3,D}%% strictly exceeds every density attainable by a fully 3-term-progression-free residue set at any period %%p >= D+1%%. An escaping extremizer is locally 3-AP-free but not globally: it exploits the restriction to *small* differences rather than evading progressions altogether.

Two structural facts make the comparison computable.

- **(F1)** If %%D >= floor((p-1)/2)%% then forbidding differences %%{1..D}%% inside %%Z_p%% forbids every 3-term progression family of %%Z_p%%, so %%cap_D(Z_p) = cap_3(Z_p)%%. For **even** %%p%% the degenerate difference %%d = p/2%% must be included: it forbids %%x_r = x_{r+p/2} = 1%%. Omitting it over-counts the cap - it reported %%cap_3(Z_14) = 6%% where the truth is %%4%%.
- **(F2)** Hence %%alpha_{3,D} = max_{p >= D+1} cap_D(Z_p) / p%%, and the %%p = D+1%% term is exactly %%cap_3(Z_{D+1})/(D+1)%%.

| D | alpha_{3,D} | witness period | first progression difference in the witness | best fully-free density at period >= D+1 | verdict |
|---|---|---|---|---|---|
| 1 | 2/3 | 3 | 3 | 2/3 (p=3) | Roth-attained |
| 2 | 2/3 | 3 | 3 | 2/3 (p=3) | Roth-attained |
| 3 | 1/2 | 4 | 4 | 1/2 (p=4) | Roth-attained |
| 4 - 8 | 4/9 | 9 | 9 | 4/9 (p=9) | Roth-attained |
| 9 | 2/5 | 10 | 10 | 2/5 (p=10) | Roth-attained |
| 10 | 4/11 | 11 | 11 | 4/11 (p=11) | Roth-attained |
| 11 | 1/3 | 12 | 12 | 1/3 (p=12) | Roth-attained |
| **12** | **56/177** | **177** | **13** | **6/19 (p=19)** | **ROTH-ESCAPING** |
| 13 | 6/19 | 19 | 19 | 6/19 (p=19) | Roth-attained |
| 14 - 16 | 6/19 | 19 | 19 | 6/19 (p=19) | Roth-attained |

**D = 12 is the unique Roth-escaping cutoff in 1 <= D <= 16**, and it escapes by exactly the margin that Proposition 5 measured:

 56/177 - 6/19 = 2/3363.

Its certified extremizer has **56** residues in %%Z_177%% and **contains** a 3-term progression of common difference **13**; the best fully progression-free density at any period %%p >= 13%% is %%cap_3(Z_19)/19 = 6/19%%. Every other cutoff is Roth-attained: its extremizer is a genuine progression-free set (its first progression difference equals its period) and its density is exactly %%cap_3(Z_p)/p%% at the optimal period.

**Interpretation.** At %%D = 12%% the local problem leaves the Roth regime. The extremal set has 56 elements in %%Z_177%% where a progression-free set has at most %%cap_3(Z_177)%% - and the two are qualitatively different objects, not merely different sizes. This is the sharpest available evidence that %%alpha_{k,D}%% is a *shadow* of %%r_k(N)%% and not a rescaled copy: the larger the cutoff, the more the local optimum exploits the restriction instead of Roth-type avoidance. It also explains why Proposition 5 and this comparison fail **at the same cutoff and by the same margin** - both are limited by the same best fully progression-free set at %%Z_19%%, and %%Z_19%% is not visible to a period-<=40 search of the *exact* optimum.

**Methodological corollary (what a bounded-period sweep can and cannot do).** A periodic witness of density `c/p` proves only that `alpha_{k,D} >= c/p`. A bounded-period sweep is therefore a **lower-bound device**: for a cutoff whose exact value is already certified, widening the sweep cannot raise the recorded optimum, because no witness can exceed the certified maximum. The only datum a wider sweep can add for such a cutoff is a *different* witness of the same density. Widening the sweep is informative only for cutoffs whose exact value is unknown - and there the exact route is the one that stops first, because the constraint graph grows by roughly a factor of two per unit of `D` (7 316 300 states at `(k,D) = (5,6)`, 1 794 256 at `(3,16)`). This is the honest reason the sweep in Proposition 5 was not pushed past period 60: for every cutoff in `1 <= D <= 16` the exact value is known, so the extension is mathematically incapable of changing the answer. The probe therefore records the **minimal realising period** of each certified extremizer instead - `3, 3, 4, 9, 9, 9, 9, 9, 10, 11, 12, 177, 19, 19, 19, 19` for `D = 1..16` - which is the datum that actually characterises the cutoff.

**Limit.** The comparison is exact for periods %%p <= 60%% (and for %%p = 177%% where the solver resolves it). Periods beyond that are **not** closed here. Roth's theorem makes %%cap_3(Z_p)/p -> 0%%, but with an ineffective threshold, so no claim is made about the tail. A reviewer with a sharper explicit Roth-type bound could close the tail or show that it cannot be closed this way.

---

## 4. Verification architecture: why these numbers are not self-certified

The central methodological risk in a computational mathematics write-up is that the verifier and the prover share a bug. The answer used here is to route every claim through **three mutually independent routes** plus two independent certificate checks.

| Route | Method | Independence | Cost at (k,D) = (3,16) |
|---|---|---|---|
| **M1** | Maximum cycle mean of the constraint graph via tropical power iteration (numpy), with a potential certificate. | New graph builder, new solver, new certificate checker. | 1794256 states, 21 s |
| **M2** | Integer program over `Z_p` solved by HiGHS MILP. | Shares no code with M1; different mathematical object (finite group rather than infinite shift). | seconds per p |
| **M3** | Linear-programming relaxation over `Z_p` (HiGHS). | An upper bound on M2, hence an upper bound on `alpha_{k,D}`; catches integrality assumptions. | sub-second per p |
| **C1** | Potential inequality re-checked on every edge without the search code. | Certificate checker does not import the solver. | - |
| **C2** | Witness re-checked by brute force on a long finite segment, without modular reasoning. | Does not touch the constraint graph at all. | - |

**Agreement achieved.** All 24 previously stored certificates were reproduced by M1 with both certificate checks passing, and the M2 integer-programming route independently reproduced the exact densities for `D = 1` through `11` and `13` through `16`, failing only at `D = 12` - exactly where it is supposed to fail, per Proposition 5.

**Cost boundary.** The largest constraint graph computed here has 7316300 states, at `(k,D) = (5,6)`. The potential certificate at that size is a vector of 7316300 integers. This is the point at which the *exact* route stops being the right instrument: past it one wants a bound rather than a value. That boundary is reported as a limitation, not hidden.

---

## 5. Adjacent domains (portals, tunnels, and where the local function really lives)

### 5.1 A terminology collision that must be flagged: r_{k,D}

O'Bryant's 2008 paper *Sets of integers that do not contain long arithmetic progressions* introduces

 r_{k,D}(N) = the maximum size of a subset of [N] containing no k-term D-progression,

where a **k-term D-progression** is a sequence `a_1,...,a_k` lying on a polynomial of degree at most `D` (equivalently, whose `(D+1)`-st differences vanish). This is **not** the object studied here. The difference-bounded object of this paper forbids `k`-term *arithmetic* progressions whose common difference lies in `{1,...,D}`. The two notions agree only at `D = 1`, where a degree-at-most-1 polynomial progression is exactly an arithmetic progression.

This matters because both objects are described in the same words - 'the maximum size of a subset of [N] with no k-term progression of bounded parameter' - and because their behaviour differs qualitatively: O'Bryant's `r_{k,D}` in the polynomial sense admits polynomial progressions, so its lower bounds retain a non-vanishing exponent of `log N`, whereas the difference-bounded `alpha_{k,D}` decays to zero by Roth and Szemeredi. Any write-up that uses the symbol `r_{k,D}` for either object without defining it will be misread. **Recommendation: reserve `alpha_{k,D}` for the difference-bounded quantity, as this paper does.**

### 5.2 The counting route, and the November 2026 manuscripts

`[inherited-unverified]` - recorded from the concurrent dossier in this workspace and not re-derived here.

The Pollard and OpenAI Codex manuscript *Counting progression-free subsets at almost every logarithmic scale* (27 November 2026) studies `I_k(n)`, the **number** of `k`-term-progression-free subsets of `[n]`, rather than their maximum size. Its Theorem 1 states, with `alpha = 1/ceil(log2 k)`, an averaged estimate for the mean of `log_2 I_k(n) / r_k(n)` weighted by `1/n` over `n <= X`, bounded by `O_k( log log X * (log X)^{1-alpha} )`, and asserts that along a set of logarithmic density one, `log_2 I_k(n) = (1+o(1)) r_k(n)`. The manuscript credits Morris, Ortega and Rue for the sharp exponent along an infinite sequence for `k >= 5` and for the upper bound `2^{O_k(r_k(n))}` at all lengths, and uses Theorem A of Campos and Samotij (hypergraph containers) as an input. It states explicitly that *the all-length counting question and the extremal asymptotic in Erdős Problem #142 both remain open*.

This is a genuine adjacent portal rather than a restatement: counting `k`-AP-free subsets and bounding `r_k(N)` are different questions, and the manuscript's own mechanism - a short-range estimate on `f(s) = log(2s / r_k(2s))` for the dyadic density - is the same quantity that appears in the local-to-global comparison developed in the companion dossier `SCALE_COMPARISON.md` in this workspace.

### 5.3 Hypergraph independent sets

Jenssen, Perkins, Potukuchi and Simkin (*The replica symmetric solution for hypergraph independent sets in the critical regime*, arXiv:2610.10433, 7 October 2026) prove a variational formula for the logarithmic asymptotics of a non-existence probability in a class of combinatorial problems that explicitly includes *avoiding k-term arithmetic progressions in random subsets of integers*. The mechanism is the replica-symmetric Bethe free energy formula for a hypergraph hardcore model, interpolating between Janson's inequality and the hypergraph-containers regime. This is the sharpest available asymptotic for the *counting* regime and sits orthogonally to #142's extremal question - the two together describe how many `k`-AP-free sets there are and how large the largest one is.

### 5.4 The construction side

`[registry-indexed]` and `[inherited-unverified]`. Behrend (1946) gives `r_3(N) >= N exp(-C sqrt(log N))`; Rankin (1961) generalises to `k` with a Rankin-type exponent; O'Bryant (2008) gives a quantitative form with explicit constants; Elsholtz, Hunter, Proske and Sauermann (2024) improve the leading constant in Behrend's construction. On the upper-bound side: Kelley-Meka and Bloom-Sisask give three-term bounds of the shape `N exp(-c (log N)^{1/9})`, Green-Tao give `r_4(N) << N / (log N)^c`, and Leng-Sah-Sawhney (2024) give `r_k(N) << N exp(-(log log N)^{c_k})` for every fixed `k >= 5` (the qualifier `k >= 5` is in the paper's abstract and is stated here because it is easy to drop when the bound is quoted second-hand). The dossier in this workspace additionally records a 2026 manuscript by Raghavan and a Zenodo manuscript by Berke Can Kiral, the latter identifying its own argument and review as AI-generated; **neither was independently verified here**, and no status claim is made about either.

### 5.5 The shape questions that a local function could in principle attack

Two shape-level questions are natural targets, and this paper supplies data for both without solving either.

- **Erdős's r_k(n)/r_{k+1}(n) -> 0 question** (`[registry-indexed]`). The exact finite values in Table 5 give ratios `r_3(n)/r_4(n)` and `r_4(n)/r_5(n)` over a computable range, but a finite trend is not a limit. The companion dossier in this workspace derives, from the differing exponents of the upper and lower bounds, that `r_3(N)/r_m(N) -> 0` for every fixed `m >= 65`, and hence that some fixed `j in {3,...,64}` satisfies `liminf r_j(N)/r_{j+1}(N) = 0`. That is a genuine partial answer to the shape question; it does not identify `j`, and it does not show the ratio limit exists.
- **Strict subadditivity under doubling.** `r_k(2m) <= 2 r_k(m)` is immediate from partitioning, and it is strict for many small `m`; Table 5 and the stored half-extension table record the deficit `2 r_k(m) - r_k(2m)` exactly. Strictness is a *shape* fact rather than a *bound* fact, and it is the kind of fact an asymptotic formula would have to respect. `[conjectural]` We conjecture that the deficit is unbounded as `m -> infinity`; this is not proved and is not used anywhere in this paper.

---

## 6. The residual gap, stated precisely

This section exists to prevent the paper from being misread as progress toward #142.

**What has been shown.** `alpha_{k,D}` is exactly computable and machine-certifiable; its values are known over a range that now reaches `D = 16` for `k = 3`, `D = 8` for `k = 4` and `D = 6` for `k = 5`; its complete behaviour on all 256 families inside `{1,...,8}` is tabulated; and the previously stored frontier is independently confirmed.

**What has not been shown.**

1. **No asymptotic formula for `r_k(N)` is produced, improved, or approximated.** Nothing in this paper narrows the interval of admissible `f_k` in #142.
2. **No rate of decay for `alpha_{k,D}` as `D -> infinity` is established.** This is the crux. `alpha_{k,D} -> 0` is a consequence of Roth and Szemeredi, but the *rate* is unknown, and (F1) says `r_k(N)/N <= alpha_{k,D}` for all `D`. A quantitative decay rate for the local function would be a genuine input to any density-increment proof; none is available.
3. **No converse to (F1) is established.** The inequality `r_k(N) <= N alpha_{k,D}` is one-sided and strict in general. The companion dossier's window estimate bounds how often the local function misleads at the dyadic scale, but no result here says the local function *determines* the global asymptotic.
4. **The period needed to realise the optimum can exceed any searched bound.** Proposition 5 measures this at `D = 12`. Every bounded-period claim is therefore conditional on the search bound, and the bound must be reported.

**The honest summary.** The local function is exactly computable, and computation is not the bottleneck. The bottleneck is that no known argument turns a local density profile into a two-sided asymptotic for the global extremal function. That is the same gap Erdős described in 1980 when he called the problem 'probably unattackable at present'.

---

## 7. Reproduction

### 7.1 Layout

~~~
research/runs/COMB-039_erdos142_local_density/
  mcode_alpha.py        # independent solver library (M1/M2/M3 + certificate checks)
  mcode_selftest.py     # reproduces the 24 pre-existing certificates from scratch
  mcode_frontier.py     # 256-family table, extended cutoffs, bounded-period cap table
  mcode_classify.py     # minimal/maximal frontier + witness upgrade analysis
  mcode_rk.py           # exact r_k(N) by integer programming + ratio tables
  mcode_conflict.py     # head-to-head cross-check of the two decision procedures
  mcode_verify.py       # single entry point: re-verifies every claim in this paper
  README.md
  results/
    frontier.json
    frontier_classification.json
    rk_tables.json
~~~

### 7.2 Command

~~~bash
python research/runs/COMB-039_erdos142_local_density/mcode_verify.py --all
~~~

### 7.3 What the single verification command does

`mcode_verify.py --all` performs, in order: (i) reproduction of all 24 pre-existing certificates with both certificate checks; (ii) recomputation of the 256-family table with per-family witness and certificate verification; (iii) recomputation of the frontier classification and comparison against the stored lists; (iv) the bounded-period integer-programming sweep; (v) brute-force-versus-integer-programming validation of `r_k(N)` for `n <= 16`; (vi) the witness-upgrade audit. It exits non-zero on any disagreement.

---

## 8. References

1. T. F. Bloom, *Erdős Problem #142*, https://www.erdosproblems.com/142 (registry entry, accessed 2026-11-29).
2. T. F. Bloom, *Erdős Problem #3* (`r_k(N) = o(N/log N)`), https://www.erdosproblems.com/3.
3. T. F. Bloom, *Erdős Problem #139* (`r_k(N) = o(N)`), https://www.erdosproblems.com/139.
4. P. Raff and D. Zeilberger, *Finite Analogs of Szemeredi's Theorem*, arXiv:0907.2831.
5. B. O'Bryant, *Sets of integers that do not contain long arithmetic progressions*, arXiv:0811.3057.
6. J. Pollard and OpenAI Codex, *Counting progression-free subsets at almost every logarithmic scale*, 27 November 2026.
7. M. Jenssen, W. Perkins, A. Potukuchi and M. Simkin, *The replica symmetric solution for hypergraph independent sets in the critical regime*, arXiv:2610.10433.
8. T. Bloom and O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528.
9. Z. Kelley and R. Meka, *Strong bounds for 3-progressions*, arXiv:2302.05537.
10. T. Bloom and O. Sisask, *An improvement to the Kelley-Meka bounds on three-term arithmetic progressions*, arXiv:2309.02353.
11. B. Green and T. Tao, *New bounds for Szemeredi's theorem, I: Progressions of length 4 in finite field geometries*, Proc. London Math. Soc. (2017).
12. J. Leng, A. Sah and M. Sawhney, *Improved Bounds for Szemeredi's Theorem*, arXiv:2402.17995 (2024).
13. K. Elsholtz, Z. Hunter, D. Proske and M. Sauermann, *Improving Behrend's construction: Sets without arithmetic progressions in integers and over finite fields*, arXiv:2406.12290 (2024).
14. P. Erdős, *Some old and new problems in various branches of mathematics*, 1980.
15. P. Erdős, *Problems and results in additive number theory*, 1981.
16. E. Szemeredi, *On sets of integers containing no k elements in arithmetic progression*, 1975.

---

## 9. Findings register

Classified strictly into the repository's ten classes: `bug`, `error`, `issue`, `problem`, `concern`, `dilemma`, `conflict`, `gap`, `hole`, `blindspot`. Every entry names its evidence tier.

### 9.1 bug

- **B1.** *Boolean-mask out= view silently discards updates* (`[program-audited]`). In NumPy, `arr[mask]` under boolean indexing returns a **copy**, so `np.maximum(a[mask], b[mask], out=a[mask])` writes into a temporary and loses the result. This bit the tropical iteration used here and produced a silent `alpha = 0` for all 24 test cases rather than an error. It is recorded because it is a *silent* failure mode in exactly the kind of vectorised max-plus code this subject generates, and because an independent certificate check catches it - which is the argument for keeping certificate checks independent.
- **B3.** *The degenerate half-period constraint in the cyclic Roth function* (%%[program-audited]%%). When computing %%cap_3(Z_p)%% by forbidding the difference families %%d = 1..floor((p-1)/2)%%, the degenerate difference %%d = p/2%% for **even** %%p%% is omitted. In the integer semantics that difference is not degenerate: an arithmetic progression of common difference %%p/2%% is the genuine progression %%x, x+p/2, x+p%%, whose residues are %%r, r+p/2, r%%, so the constraint %%x_r + x_{r+p/2} + x_r <= 2%% forbids %%x_r = x_{r+p/2} = 1%%. The omission over-counted the cap - it reported %%cap_3(Z_14) = 6%% where the truth is %%4%%, and %%cap_3(Z_18) = 8%% where the truth is %%5%% - and would have manufactured a spurious "Roth escape" at every cutoff. It was caught by cross-checking the caps against the certified %%alpha_{3,D}%% values, since a cap larger than the certified optimum is impossible. The fix is recorded in the probe, and the corrected caps are what Table 6 uses. Note that the earlier bounded-difference computations were **not** affected: they forbid actual integer differences %%1..D%%, which include %%p/2%% whenever it is at most %%D%%.
- **B2.** *Weight-scale omission in the potential recursion* (`[program-audited]`). The potential must accumulate `q * bit(v) - p` per edge, while the cycle-mean iteration accumulates `bit(v)`. Using the same helper for both produces a potential satisfying no valid inequality, and the resulting certificate passes a naive self-check while certifying nothing. Caught by requiring the extracted witness to have density exactly `p/q`.

### 9.2 error

- **E1.** *No false claim was found in the previously stored computational artefacts.* All 24 certificates verify; both frontier lists verify; all 19 recorded witnesses are genuinely admissible for their families and genuinely exceed `4/9`. The defects below are deficiencies of *tightness* and of *coverage*, not false statements. Recorded explicitly so that the register is not padded.

### 9.3 issue

- **I1.** *Three of nineteen recorded witnesses are not tight* (`[program-audited]`). `(2,3,4,7,8)` has witness `5/11` but true density `6/11`; `(2,3,6,7,8)` has witness `1/2` but true density `10/19`; `(3,4,5,6,7,8)` has witness `5/11` but true density `6/11`. The stored verifier only tests that the witness is admissible and exceeds `4/9`, so it cannot detect this. Better witnesses are supplied in Table 3.
- **I2.** *The witness verifier cannot detect a suboptimal witness* (`[program-audited]`). There is no test in the existing chain that compares a recorded witness against the certified optimum. Adding such a test would have caught I1 immediately.
- **I3.** *Short-witness search bounds are not reported as bounds* (`[program-audited]`). The earlier counterexample search covers periods `1..14`. Any conclusion of the form 'this family does not force the bound' drawn from it is conditional on that bound, and Proposition 5 shows the bound is not slack in general.

### 9.4 problem

- **P1.** *Erdős #142 is open, including for k = 3* (`[registry-indexed]`). No asymptotic formula for `r_k(N)` exists. This document does not change that.
- **P2.** *The word 'asymptotic' is doing unexamined work in the problem statement* (`[registry-indexed]`). An asymptotic formula requires a specified `f_k`; Erdős's 1980 survey asked the weaker order-of-magnitude question, and a 2026 forum discussion asks whether a full-sequence asymptotic should be expected at all (`[inherited-unverified]`). A submission that supplies only bounds does not answer #142.

### 9.5 concern

- **C1.** *The local function is a shadow with no known converse.* `r_k(N) <= N alpha_{k,D}` is one-sided. If the shadow is loose at the scales that matter, then a very large amount of exact local computation buys nothing for #142. Nothing in this paper measures that looseness.
- **C2.** *Terminology risk is high and the collision is live* (`[registry-indexed]`). Section 5.1: O'Bryant's `r_{k,D}` is a different object from this paper's `alpha_{k,D}`, and the two are routinely described in the same words.
- **C3.** *The November 2026 manuscript landscape is unstable* (`[inherited-unverified]`). At least four separate 2026 manuscripts bear on this problem (Raghavan; Kiral, self-declared AI-generated; OpenAI quasipolynomial; Pollard-Codex). Their status was not verified here and may change. Nothing in this paper depends on any of them.

### 9.6 dilemma

- **D1.** *Exactness versus reach.* The certificate route gives exact rationals but needs a potential over up to 7316300 states, and the graph grows by roughly a factor of two per unit of `D`. Past `D = 16` for `k = 3` the exact route stops being practical, yet those are precisely the `D` where an *upper bound* rather than a value would be needed for #142. Choosing between exactness and reach is a real methodological fork, and this paper takes the exact side and reports the boundary.
- **D2.** *Publish now or wait for review.* The repository's academic-review protocol states the instrument is published openly as a living, falsifiable research instrument and is **not yet externally peer-reviewed**. Publishing a complete, exactly-certified local-density computation now is defensible; waiting for review would delay usable certified data. This paper resolves it in favour of publishing with explicit tiers, on the grounds that the claims are machine-checkable and the tiers make the unreviewed parts visible.

### 9.7 conflict

- **F1.** *Definitional conflict with O'Bryant's notation* (`[registry-indexed]`). Same phrase, different mathematical object; coincides only at `D = 1`. See Section 5.1.
- **F2.** *Manuscript versus formalization* (`[inherited-unverified]`). The companion dossier records that the OpenAI quasipolynomial manuscript's Theorem 1.1 claims a bound of the shape `C_k exp(-c_k (log N)^{eps_k})`, while the selected Lean theorem in that project defines a weaker quantitative target of the shape `C_k exp(-c_k (log log N)^{1+eta_k})`; the formalised statement does not match the manuscript's headline inequality. This is an instance of the general failure mode of reading a formalization as a proof of a manuscript's main theorem, and it is exactly why this paper's Theorem 2 insists that the *certificate* and the *claim* are checked against each other rather than against a human reading.
- **F3.** *Mis-titled and over-generalised inherited citations* (`[program-audited]`). The concurrent dossier in this workspace cites arXiv:2402.17995 under the title *Quasipolynomial bounds on the inverse theorem for the Gowers U^{s+1}[N]-norm*. The arXiv record for that identifier is **Improved Bounds for Szemeredi's Theorem** by Leng, Sah and Sawhney; the quasipolynomial inverse-theorem work is a different paper. The underlying *bound* is real and correctly transcribed - the abstract states `r_k(N) \ll N exp(-(log log N)^{c_k})` - but the dossier states it for *all* fixed `k`, whereas the theorem is for `k >= 5`. Every arXiv identifier cited in Section 8 of this paper was re-fetched and its title, authors and date checked against the arXiv record.
- **F4.** *Identifier collision* (`[inherited-unverified]`). The dossier records that the digits 2611.03316 identify a graphene paper on arXiv and an unrelated manuscript on the aiXiv index. Identifier hygiene is a prerequisite for the registry claims in this repository to mean anything.

### 9.8 gap

- **G1.** *No decay rate for alpha_{k,D} as D -> infinity.* The central gap. `alpha_{k,D} -> 0` is known; the rate is not.
- **G2.** *No converse to the local upper bound* `r_k(N) <= N alpha_{k,D}`.
- **G3.** *No proof that r_k(n)/r_{k+1}(n) -> 0 for any specific k.* Only the indirect existence argument for some `j in {3,...,64}` is available (`[inherited-unverified]`).
- **G4.** *No explicit f_k such that r_k(N) ~ f_k(N).* This is #142 itself.

### 9.9 hole

- **H1.** *The period-177 witness at D = 12 is a hole in every bounded-period method* (`[program-audited]`). Quantified in Proposition 5 as `2/3363`.
- **H2.** *The plateau lengths are unbounded in principle but unknown in fact.* `alpha_{3,D}` is constant on `[4,8]` and `[13,16]`; nothing here bounds the length of such a plateau, and a long plateau is exactly where an extra difference is silently redundant.
- **H3.** *The certificate size is a practical hole.* A potential over 7316300 states is checkable but is not a human-verifiable artefact; the witness, by contrast, is a short string. Any future extension should prefer witness-based certificates.

### 9.10 blindspot

- **BL1.** *Self-certification.* The existing chain verifies certificates using code that reuses the same graph builder and the same notion of admissible words. A shared bug in the graph construction would cancel out and be invisible. This paper's answer is route M2, which shares no code and is expressed over a different mathematical object.
- **BL2.** *Bounded-period witness search* (`[program-audited]`). Periods `1..14` cannot see the `D = 12` optimum. The frontier it produced for `{1,...,8}` turned out to be correct - confirmed here - but that was luck relative to the method.
- **BL3.** *The 4/(D+1) coincidence invites over-generalisation* (`[program-audited]`). It holds for `D = 8,9,10,11` and fails at `D = 12` and `D = 13`. A pattern read off four data points is not a law.
- **BL4.** *Eye-counting binary words.* During the preparation of this paper, two witness words were initially believed to have inconsistent densities because a long binary string was miscounted by hand. Every density in this paper is computed in code and asserted, never transcribed by eye. Recorded as a process blindspot with a concrete remedy: assert, do not transcribe.

---

## 10. Appendix: the owner-supplied Google-AI dump, audited

The owner supplied `Google AI Search Ideas.txt` (3,644 lines, 377 KB, 59 answer blocks) - a
long AI research session on Problem #142. It was audited line by line against the
certified registers of the companion atlas (`0thernes/erdos-142-atlas`) and against the
local-density tables computed here. **It is a quarry, not an authority.** Two independent
seats audited it (Neon 4, Wave 4; MCode, second pass); their rows are now registered as
`FINDINGS` `NT01`-`NT12` and `MC14`-`MC22` in the atlas, and `BOUND_ZOO` `NTB01`-`NTB14`
carries the resulting theorems.

### 10.1 Twelve concrete errors in the dump

| Row | Class | The dump says | The truth |
|---|---|---|---|
| NT01 | error | Behrend `2 sqrt 2 = 2.828` and EHPS `2.667` inside `exp(-c sqrt(ln N))` | base-2 vs natural-log units. Natural-log: Behrend `2 sqrt(2 ln 2) = 2.354820`, EHPS `2 sqrt(ln(24/7)) = 2.220039`, 555tery `2 sqrt(ln(250/73)) = 2.219010`. The bases differ by exactly `sqrt(ln 2) = 0.8325546111576977` |
| NT02 | error | Cantor-to-Behrend crossover at `N = 4.7 x 10^22` | inflated by seven orders of magnitude; the exact integer is `N = 27^11 = 5.56 x 10^15` at `(d, m) = (11, 14)`, and `r_3(10^4343)` scales as `10^4247`, not `10^4227` |
| NT03 | error | `r_3(100) = 30`; nobody knows `r_3(150)`; the wall is at `N = 123` | `r_3(100) = 27`, `r_3(123) = 32`, `r_3(150) = 35`, exact through `r_3(211) = 43`; the certified wall is at least 212 |
| NT04 | error | the dimension-rounding wobble is `O(1)` and blocks a smooth formula | `g(d) = d ln 2 + 2 ln N / d` is already the total exponent; the rounding loss is `Theta(1/sqrt(ln N))` and vanishes |
| NT05 | error | `L^p` balls fail because `d/dp (p/2) = 0` | that derivative is `1/2`; the real split at `p = 2` gives an invariant shell count `d M^2` for every fractional `p` in `(1, 2]` |
| NT06 | gap | Raghavan 2026 proves `N exp(-c (log N)^(1/6))` cleanly | Raghavan carries a `loglog` loss; Kiral, 555tery and OpenAI 2026 are all missing from the dump |
| NT07 | bug | the Klein-bottle violation at `N = 20` is `2(22) - (10+14) = 20 = 2(10)` | that repeats `a = b = 10` and never uses 20; the true triple is `(4, 14, 10)`, and the palindromic sets at `N = 30, 41` do **not** self-destruct (`r_3^KB(30) = 12`, `r_3^KB(41) = 16`) |
| NT08 | error | assorted counts: `N = 10` has value 4 beside a five-element set; palindrome pairs sum to 41; `d! = exp(sqrt(log N) loglog N)` | 5; they sum to 40; Stirling gives the missing factor `1/2` |
| NT09 | error | `142.lean` uses an existential quantifier over `f` | it defines `answer := sorry`, omits `3 <= k`, and carries a stale research-open tag |
| NT10 | conflict | forcing or large-cardinal independence for the truth of the asymptotics | every such statement is arithmetical and therefore absolute by Shoenfield absoluteness |
| NT11 | error | 3-AP-freeness is an OR of conjunctions | accepting a free set is a conjunction of 3-CNF clauses; the OR detects the complement language |
| NT12 | blindspot | object #20 is completely unstudied | Davis, Entringer, Graham and Simmons (1977) already proved it |

### 10.2 What the dump contributes that survives

- The **formula-class problem** (the Lean loophole `f := r`) is stated correctly and is
 already canonical in the atlas. The dump misses the diagonalization point: no countable
 grammar captures every sequence, so the class is a choice, not a discovery.
- Four **leads** survive as leads: the integer-dimension ripple (with NT04's corrected
 vanishing rate), the optimal constant as an infinite-dimensional entropy programme, the
 Gaussian-tilted / annulus digit search, and the Sum-of-Squares + local-window hybrid.
 None is a result.
- **Twenty-five 'unstudied objects'** are formalizable but not new, and 12 of them are
 now settled: the holographic membrane is exactly `r_3^partial(N) = 4` for `N >= 5`;
 simultaneous midpoint erosion collapses to `{0, N-1}` in one tick; the carryless XOR
 variant is `Theta(N)`, not sub-exponential; the monotone-permutation variant is `N` for
 every `k >= 3`; the parity-locked variant is `Theta(N)`; the braid and prime-complexity
 variants are `o(N)`; the syndetic gap obeys `tau_min(N) >= N / (r_3(N) + 1)`; the
 AM-GM variant is sandwiched between `(6/pi^2 - o(1)) r_3(floor(N/2))` and `r_3(N)`; the
 Klein-bottle variant is sandwiched between `r_3(floor(N/2))` and `r_3(N)`; the disjoint
 two-shell variant breaks exactly at the van der Waerden threshold `W(3,2) = 9`; and the
 golden-ratio variant is trivially `N`. **The remaining 13 gaps are preserved.**

### 10.3 The dump does not know this document's subject

The transcript is entirely unaware of the bounded-difference local density function: no
`56/177`, no `8/27`, no Roth escape, no `2.220039`, no D-flow. It therefore contributes
nothing about the local object computed in Section 3, and nothing in it can be used as
evidence for or against the tables above.

### 10.4 The MCode independent second pass

Nine further findings, each **executed** rather than read, are registered as `MC14`-`MC22`:

- **MC14 (bug).** `SOURCES.md` carried two rows under each of `S41`-`S48`: eight
 identifiers each meaning two different sources. `CLAIMS.md` ADL1-ADL3 and
  `92_cross_model_dedup.md` XG1-C-181 both cite `S46`/`S47`/`S48` for the pre-existing
 block. Fixed: the dump block is now `S49`-`S56`; 56 rows, 56 unique identifiers.
- **MC15 (gap).** The dump's own digest and all seven generated white-paper formats
 asserted a `FINDINGS` block `GA01`-`GA10` that had never existed.
- **MC16 (gap).** Two portals announced in a commit message and in the dump's ideas file
 were never written to `PORTALS.csv`.
- **MC17 (conflict).** The base-2 / natural-log constant convention, with the exact
 conversion factor and the cross-reading hazard: `2.667` against `2.219010` looks like a
 20 percent gain where the real gain is `0.001`.
- **MC18 (error).** `arXiv:2302.07211` is Bloom-Sisask on Kelley-Meka (2023), **not** the
 EHPS paper (`arXiv:2406.12290`) whose 2.667 constant the dump attributes to it.
- **MC19 (error).** The computational wall is at least `N = 212`, not 123.
- **MC20 (conflict).** The dump uses *twin sets* for two different objects.
- **MC21 (error).** The dump's `r_3(20)` witness contains the 3-AP `(2, 11, 20)`:
  `2 + 20 = 22 = 2*11`. The value 9 is right; the witness is invalid. The other twelve
 printed witnesses were re-checked and are all valid and match OEIS.
- **MC22 (bug).** The Klein-bottle rule is *defined* as `(2N+2) - (a+c) = 2b` but
 *computed* with `2(N+2)` - 44 instead of 42 at `N = 20`. Under the correct constant the
 witness is still invalid, but through `(2, 10, 20)`, `(4, 14, 10)`, `(5, 13, 11)`,
  `(1, 14, 13)` and `(14, 4, 20)`.

### 10.5 What this appendix does not claim

It does not improve any bound, does not add a claim to the register in Section 9, and does
not assert that the dump's surviving leads are theorems. It records that a second and
third audit of the same document were performed, that their results are now in the
registers rather than in prose, and that the 25 'unstudied objects' are 12 settled and
13 still open - not 25 new open problems.

## 11. Ten exact variants of the extremal object, computed to settle the quarry

Section 10 audited the owner-supplied AI transcript. That audit also produced a
computable agenda, and this section reports what was actually computed for it: probe
`COMB-040` in `research/runs/COMB-040_erdos142_variants/`, which computes **ten
well-defined finite variants** of the progression-free object exactly, for small `N`,
each by **two independent routes** that are cross-checked against each other, and settles
**three numerical claims** the transcript made.

| Quantity | Result |
|---|---|
| series computed | 21 (ten variants, several parameterised) |
| instances checked | 504 |
| disagreements between the two methods | **0** |
| witness failures | **0** |
| claim verdicts | CLAIM-1 **PARTIAL**, CLAIM-2 **TRUE**, CLAIM-3 **TRUE** |

### 11.1 The two methods

Method A is a pure-Python bitmask branch and bound over the forbidden 3-uniform
hypergraph, with greedy seeding and admissible popcount bounds - the same device family as
the prior art in `COMB-039`. Method B is a HiGHS integer programme through
`scipy.optimize.milp`, but with a *different mathematical formulation per variant*:
consecutive-pair indicators for the gap variant, a sliding-window row for the bounded-gap
variant, a shared colour variable for the twin variant, support variables for the saturated
set, residue indicators for the modular variant, and residue enumeration against the
programme for that last one. The two routes share no code, and every witness is re-checked
by a checker written from the definition of its variant rather than from the solver.

### 11.2 The three claims, settled

- **CLAIM-2 is TRUE.** The standard table `r_3(N)` for `N = 1..19` is reproduced exactly,
 and agrees with the repository's own prior art `rk_tables.json` from `COMB-039` over the
 overlapping range.
- **CLAIM-3 is TRUE.** The transcript claims that the palindromic optimal sets at `N = 30`
 and `N = 41` *self-destruct* under Klein-bottle wrapping. They do not: `r_3^KB(30) = 12`
 and `r_3^KB(41) = 16`, and the canonical Cantor crystal survives the twist intact.
- **CLAIM-1 is PARTIAL, and the distinction is the whole point.** The Klein-bottle value
  `r_3^KB(20) = 8` against `r_3(20) = 9` is **right**, and `r_3^KB(N) = r_3(N)` for every
  `N = 1..19` holds. But the transcript's *witness* for `r_3(20)`,
  `{1, 2, 4, 5, 10, 11, 13, 14, 20}`, is **not 3-AP-free**: it contains `(2, 11, 20)`, since
  `2 + 20 = 22 = 2*11`. Its *explanation* is also wrong twice over - the rule is defined as
  `(2N+2) - (a+c) = 2b` but computed with `2(N+2)`, i.e. 44 instead of 42 at `N = 20`, and
 the triple it names, `(10, 14, 20)`, is degenerate because its midpoint is an endpoint. The
 six genuine reflection progressions inside that witness are `(1, 14, 13)`, `(2, 13, 14)`,
  `(2, 10, 20)`, `(4, 14, 10)`, `(5, 13, 11)` and `(14, 4, 20)`. The claim also labels a
 19-number list as the range `N = 1..22`, so it is three entries short, and the three
 missing values are all 8.

### 11.3 What the variants are, and one of them is redundant

The ten variants are the erosion process, the gap-sequence constraint, the bounded-gap
constraint, the carryless-XOR constraint, disjoint twin sets, maximal against saturated sets,
the parity-locked constraint, the modular constraint, the Klein-bottle twist, and the
AM-GM hybrid. One of the transcript's constructions turns out to be **redundant**: 3-AP
freeness already forces `a` and `c` to share a parity, so the parity of the midpoint is
never free, and the 'additional' prohibition adds nothing. The variant therefore reduces to
3-AP-free sets with equally many even and odd elements.

Three of the ten share their object with the transcript's own published sequences - the
Klein-bottle, carryless-XOR and AM-GM variants - and all three agree with it on **every**
overlapping value, with **0 disagreements**. The transcript's remaining three published
sequences are not recomputed here and are not claimed to be.

### 11.4 The limits of this computation

The committed artefact is the `--quick` sweep: every series is computed for `N = 1..24`.
The `--all` sweep was started but did not finish inside the session, because the HiGHS
route for `r_3(N)` beyond `N = 24` is the known bottleneck - the prior art in `COMB-039`
already records that the `N = 60` solve exceeds a 120 s time limit. **No number in this
probe is claimed beyond the range recorded in the artefact.**

### 11.5 What this section does not claim

It improves no bound on `r_k(N)`, produces no asymptotic formula, and adds no row to the
register in Section 9. The parent problem remains **open**.

## 12. The Heisenberg-vs-Torus test for k = 4 (COMB-041)

Section 10 audited the owner-supplied AI transcript; Section 11 reported the ten variants
computed from it. This section reports the first experiment in which the atlas's own
representation-theoretic claim - the Fourier-Bohr-Nilmanifold obstruction tower of
Section 5 - is put to a numerical test.

### 12.1 The toolchain

The audit of the owner's tsotchke corpus (17 personal repositories, 10 corporate
repositories under Tsotchke-Corporation, and 3 collaborator repositories) turned up
tsotchke/libirrep: a high-performance SO(3)/SU(2)/O(3)/SE(3) representation-theory
library with 617 exported symbols, shipping a prebuilt MinGW DLL. No compiler is required
to use it - the DLL loads through ctypes with the MinGW runtime directory on the DLL
search path - so the library is usable on a host with no C toolchain. Its exported
Heisenberg, Wigner-D and Clebsch-Gordan routines are exactly the representation theory
that the k = 4 obstruction claim rests on.

### 12.2 The certificate

Three checks, all passing, all executed against the library:

| Check | Statement | Measured |
|---|---|---|
| C1 | the Wigner-D matrices are unitary | max abs(D D^dag - I) = 6.66e-16 |
| C2 | the Clebsch-Gordan coefficient supplying the Heisenberg cocycle constant | 0.7071067811865475 = 1/sqrt(2) |
| C2b | the spin-1 multiplet splits as {1, 1/sqrt(2), 1/sqrt(2), 1} | 1.0 and 0.7071067811865475 |
| C3 | the small-d functions are orthogonal | off-diagonal max 9.2e-17; this ABI normalises the Gram matrix to 2*I, not 2/(2j+1)*I (ratios 3, 5, 7 for j = 1, 2, 3) |

C2 also pins the ABI's argument convention, which is easy to get wrong: of four
conventions tried, only the one with both magnetic numbers at +1/2 and -1/2 carries the
1/sqrt(2) that the cocycle needs, while the naive zero-magnetic-number convention
returns exactly 0. C3 shows the library's Gram normalisation is 2 delta rather than the
textbook 2/(2j+1) delta (ratios 3, 5, 7 for j = 1, 2, 3); the structure holds to 1e-16.

### 12.3 The computation

For the first time, the maximum density of 4-AP-free subsets of a FINITE HEISENBERG
QUOTIENT H_m = (Z/m)^2 rtimes (Z/m), with the law
(x,y,t)(x',y',t') = (x+x', y+y', t+t'+x y'), is computed by exact integer programming
and compared with the cyclic (torus) analogue - the k = 4 benchmark Green-Tao actually
used.

| m | H_m points | H_m 4-APs | max 4-AP-free | density | Z/m points | Z/m 4-APs | max 4-AP-free | density |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 0 | 27 | 1.0000 | 3 | 0 | 3 | 1.0000 |
| 4 | 64 | 1664 | 32 | 0.5000 | 4 | 2 | 3 | 0.7500 |
| 5 | 125 | 15500 | time limit | - | 5 | 20 | 3 | 0.6000 |

Two results, and the first is structural:

- **At m = 3 the Heisenberg quotient has NO 4-term arithmetic progressions at all.**
 Every element of H_3 has order dividing 3, since (x,y,t)^3 = (0, 0, 3t + 3xy) = 0, so
 a 4-term progression cannot have four distinct points. The progression length is
 bounded by the exponent of the group, and the maximum 4-AP-free subset is the whole
 group.
- **At m = 4 the nilmanifold is measurably harder to be free of 4-APs than the torus.**
 Elements of order 8 appear ((x,y,t)^4 = (0, 0, 2xy)), 1664 distinct 4-APs live on
 64 points, and the maximum 4-AP-free subset has exactly 32 elements - density exactly
 **1/2**, against the cyclic group's **3/4**.

The 4-AP-free density therefore drops from 3/4 to 1/2 at the first order where the
comparison is non-trivial. That is evidence FOR the obstruction-tower claim: k = 4 is
genuinely harder on the nilmanifold than on the torus, which is precisely why a
torus-only (quadratic-phase) argument is expected to fail at k = 4 and to need the
Heisenberg.

### 12.4 What this does not claim

No bound on r_k(N) is improved and no asymptotic formula is produced. Finite quotients
of a nilmanifold are not the nilmanifold. The m = 5 instance did not close inside the
time limit and its recorded upper bound is kept. The library certificate verifies the
representation theory, not the tower itself.

## 14. The quantum-walk variant: are Behrend defects transparent or localising? (COMB-042)

Section 11 settled ten of the transcript's variants by computation and Section 12 tested the
atlas's own obstruction tower. This section answers the transcript's most physical question,
object #23, by exact simulation.

### 14.1 The question, and a defect in it

The transcript asks: place phase-flip (Z) defects on the sites of a Behrend sphere, and
decide whether the one-dimensional Hadamard quantum walk behaves as a TRANSPARENT
DISORDERED MEDIUM (ballistic transport) or as an ANDERSON INSULATOR, with the objective
that the quantum survival probability at step t = N stays strictly above 1/2.

**That objective is vacuous.** A Z defect is unitary, so probability is conserved: the
norm is 1.000000 in every run, for every defect set. The criterion is satisfied
identically by all of them and cannot discriminate. The meaningful observables for a
phase-flip defect are the spread, the inverse participation ratio, the return probability
and the mass retained near the origin.

### 14.2 Method

Exact dense state-vector simulation of the standard discrete-time Hadamard walk on Z, on
the interval [-60, 60] with absorbing walls, one coin qubit per site; a defect multiplies
the coin state by -1 at that site. No sampling and no truncation error. Defect sites lie in
{1..40}; every set is 3-AP-free except the control.

### 14.3 Results at t = 40

| defect set | size | 3-AP-free | IPR | spread <x^2> | P(return to 0) | mass within 5 sites |
|---|---:|---|---:|---:|---:|---:|
| none (free walk) | 0 | - | 15.0905 | 469.095 | 0.015523 | 0.0787 |
| optimal r_3(40) | 15 | yes | 5.3173 | 95.424 | 0.444009 | 0.7493 |
| base-3 Cantor | 15 | yes | 5.3173 | 95.424 | 0.444009 | 0.7493 |
| random 3-AP-free (seed A) | 9 | yes | 7.0561 | 437.682 | 0.024620 | 0.1685 |
| random 3-AP-free (seed B) | 11 | yes | 7.1124 | 438.393 | 0.022559 | 0.1609 |
| contiguous block (control) | 15 | NO | 8.1654 | 215.536 | 0.015523 | 0.0788 |

(Smaller IPR means a more concentrated, i.e. more localised, wavefunction.)

### 14.4 The verdict: the hypothesis is refuted

The optimal progression-free defect set is the MOST localising pattern tested, not the
most transparent. Its IPR is 5.3173 against 7.0561 and 7.1124 for two seeded random
progression-free sets and 8.1654 for a contiguous control; its return probability is
0.444009 against 0.0246 and 0.0226 - a factor of about 19 higher than any other
progression-free set tested - and it holds the spread roughly 4.6 times more tightly.
Nearly three quarters of the probability stays trapped within five sites of the origin.

The mechanism is straightforward once seen. A maximum-size progression-free set is, by
construction, spread as evenly as it can be over {1..N} while containing no three equally
spaced sites - and that maximal multiplicity at every scale is exactly what produces
strong backscattering. A sparse random progression-free set is transparent precisely
because it is sparse.

**A bonus identity:** the base-3 Cantor set of {1..40} is EXACTLY the certified optimal
r_3(40) = 15 set {1,3,4,9,10,12,13,27,28,30,31,36,37,39,40}. The Cantor set is optimal
for r_3 at N = 40, which is why the two rows of the table coincide.

### 14.5 What this does not claim

No bound on r_k(N) is improved and #142 is untouched. The walk is simulated on a finite
interval with absorbing walls and the observation times are short (t <= 80); no
long-time localisation exponent is extracted. The defect model is a phase flip, not an
absorbing defect - for genuinely absorbing defects the survival probability becomes
meaningful and the comparison would have to be redone. The conclusion concerns the
optimal r_3(40) set, not Behrend spheres in general.

## 15. The size-controlled comparison: isolating the nilpotent structure (COMB-043)

Section 12 compared the Heisenberg group against the cyclic group. That comparison was
confounded - the groups have different orders - so Section 15 removes the confound.

### 15.1 The design

Two groups with the SAME NUMBER OF POINTS, the same generators and the same underlying
vector space:

- **A_m = (Z/m)^2 x (Z/m)** - abelian, class 1, cocycle `x*y' = 0`;
- **H_m = (Z/m)^2 rtimes (Z/m)** - class 2, cocycle `x*y' = 1`.

The group law is `(x,y,t) . (x',y',t') = (x+x', y+y', t+t' + c*x*y')` with `c = 0` or `1`.
They differ in EXACTLY ONE THING. A density difference between them is attributable to the
nilpotent structure and to nothing else. Both optima are exact integer programs, with
translation-symmetry breaking (both groups are translation invariant, so an optimum can be
translated to contain the identity).

### 15.2 Results at m = 4 (64 points per group)

| k | group | progressions | max k-AP-free | density |
|---:|---|---:|---:|---:|
| 4 | A_4 (abelian) | 896 | **36** | **0.5625** |
| 4 | H_4 (Heisenberg) | 1664 | **32** | **0.5000** |
| 5 | A_4 (abelian) | **0** | **64** | **1.0000** |
| 5 | H_4 (Heisenberg) | 1024 | **48** | **0.7500** |

### 15.3 Two readings

**(a) The nilpotent structure is a real, isolated cost.** At k = 4 the abelian group
admits a 4-AP-free subset of 36 of 64 points while the Heisenberg group admits only 32.
Same size, same generators, same vector space - only the cocycle differs. The nilpotency
costs exactly 4 points, one sixteenth of the density, with nothing else changed. The
COMB-041 comparison against Z/m was directionally right but size-confounded; this one is
clean.

**(b) The cocycle is not merely a constraint - it is the MECHANISM that CREATES longer
progressions.** At k = 5 the contrast inverts, for a structural reason. The abelian group
A_4 has NO 5-term progressions at all, because every element has order dividing 4, so its
entire group of 64 points is 5-AP-free. The Heisenberg group H_4 has 1024 distinct 5-term
progressions - its commutator has order 2, so its elements have order 8 - and its largest
5-AP-free subset is 48 of 64.

So the Heisenberg structure does not only forbid progressions more often: it manufactures
progressions of LONGER length out of the very same 64 points that the abelian group leaves
completely free. That is exactly the mechanism an obstruction tower needs. A nilmanifold is
not a torus with extra bookkeeping; it is a different progression environment.

### 15.4 What this does not claim

No bound on r_k(N) is improved. These are finite quotients of order m^3, not the genuine
nilmanifold, and no limit is claimed. Only one non-degenerate order (m = 4) has a controlled
pair so far; m = 3 is degenerate (element orders divide 3, so neither group contains a
4-AP or a 5-AP), and m = 5 is still running. The comparison is between two GROUP LAWS, not
between two asymptotic regimes of the same problem.

## 16. A better formulation, and the cocycle ladder (COMB-044)

Section 15 compared the Heisenberg group with an abelian control of the same size. This
section replaces the solver behind that comparison and then climbs the ladder with it.

### 16.1 The formulation is an equivalence, not a heuristic

Enumerating every k-AP and forbidding each one makes the linear relaxation weak and the
instance huge: H_5 has 15 500 progressions and times out even with symmetry breaking. But
the constraint factorises. If `d` is a direction, the points of any k-AP with difference
`d` lie in a single coset of the cyclic subgroup generated by `d`, and inside that coset the
progression is exactly a k-term AP with step 1 in the cyclic group of order `ord(d)`. Hence

> A is k-AP-free  **if and only if**  for every direction `d` and every coset `C` of the
> subgroup generated by `d`,  `|A n C| <= r_k(ord(d))`,

where `r_k(n)` is the k-AP-free number of `Z_n`. Both directions are immediate: a k-AP
inside A lies in one coset of one cyclic subgroup and makes that coset hold `k >
r_k(ord(d))` points; conversely a coset violating the bound contains a k-AP with
difference `d`. Each constraint is a **cardinality** constraint on a small coset, which is
a far tighter relaxation.

| instance | per-AP rows | coset constraints |
|---|---:|---:|
| H_4, k = 4 | 1 664 | **352** |
| A_4, k = 4 | 896 | **448** |
| H_5, k = 4 | 15 500 | **775** |

### 16.2 Two independent confirmations

COMB-043 computed the m = 4 row by the per-AP formulation; COMB-044 computes it again by
the coset formulation - a mathematically different model of the same problem - and every
number agrees: **36** and **64** for the abelian group, **32** and **48** for the
Heisenberg group, and zero constraints and zero progressions at m = 3. The m = 4 controlled
comparison is therefore cross-validated by two independent formulations.

| m | k | group | constraints | max k-AP-free | density |
|---:|---:|---|---:|---:|---:|
| 4 | 4 | A_4 (abelian) | 448 | 36 | 0.5625 |
| 4 | 4 | H_4 (Heisenberg) | 352 | 32 | 0.5000 |
| 4 | 5 | A_4 (abelian) | 0 | 64 | 1.0000 |
| 4 | 5 | H_4 (Heisenberg) | 32 | 48 | 0.7500 |
| 5 | 4 | A_5 (abelian) | 775 | not closed (bound 58) | <= 0.4640 |
| 5 | 4 | H_5 (Heisenberg) | 775 | not closed (bound 59) | <= 0.4720 |
| 5 | 5 | A_5 (abelian) | 775 | not closed (bound 89) | <= 0.7120 |
| 5 | 5 | H_5 (Heisenberg) | 775 | not closed (bound 89) | <= 0.7120 |

### 16.3 What this does not claim

No bound on r_k(N) is improved. The m = 5 row is **not closed**: the honest output is an
upper bound, and two bounds one point apart do not separate the two groups, so no m = 5
claim is made. m = 3 is degenerate (element orders divide 3, so neither group contains a
4-AP or a 5-AP). These are finite quotients of order m^3, not the genuine nilmanifold, and
no limit is claimed for the densities.

## 17. Statement of non-claims

This document explicitly does **not** claim:

- to have solved, advanced, or improved upon Erdős Problem #142;
- to have proved any new bound on `r_k(N)`;
- to have improved the state of the art for any three-term or longer progression bound;
- that the local density function determines the global extremal function;
- that any 2026 manuscript mentioned in Section 5 has been verified, reproduced, or found correct;
- that any result here has been externally peer-reviewed.

What it does claim is narrower and checkable: an exactly certified local-density table extending the previously computed range, a complete and independently confirmed classification of difference families inside `{1,...,8}`, a quantified demonstration that bounded-period witness search is unsound, and an explicit, machine-checkable account of how far all of this is from the parent problem.

*End of document.*
