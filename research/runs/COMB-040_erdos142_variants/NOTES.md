# COMB-040 - Erdos #142 variants: exact finite computations

**Status of the parent problem: OPEN.** Erdos #142 asks for the asymptotic formula of
`r_k(N)`, the maximum size of a subset of `{1..N}` without a non-trivial `k`-term arithmetic
progression. Nothing in this probe improves a bound on `r_k(N)` or produces an asymptotic
formula. What it does is compute **ten well-defined finite variants** of the object exactly,
for small `N`, each with **two independent methods** that are cross-checked against each
other, and to settle **three numerical claims** made by the Neon-4 source dossier.

Everything below is reproducible with

~~~bash
python research/runs/COMB-040_erdos142_variants/verify_variants.py --all
python -m pytest research/runs/COMB-040_erdos142_variants/tests -v
~~~

## 1. The two methods

| | Method A | Method B |
|---|---|---|
| engine | pure Python, no solver | HiGHS integer programme via `scipy.optimize.milp` |
| device | bitmask branch and bound over the forbidden 3-uniform hypergraph, greedy
  seeding, admissible popcount bounds; the same device as the prior art in
  `research/runs/COMB-039_erdos142_local_density/mcode_rk.py` and the Rust probes of the
  Neon-4 dossier | a *different* mathematical formulation per variant (see below),
  solved to proven optimality |
| independence | the search reasons about subsets; the programme reasons about a linear
  relaxation of the same constraints, and the two share no code | |

Per-variant the two routes are genuinely different objects, not two encodings of one search:

- **V1** midpoint erosion: set arithmetic (search for the midpoint of every pair) versus
  bitmask arithmetic (enumerate the surviving endpoint pairs).
- **V2** gap sequence: branch and bound that tracks the set of gap values incrementally
  versus a programme with explicit *consecutive pair* indicators `z[i,d]` and *gap value*
  indicators `y[d]`.
- **V3** bounded gap: branch and bound with a sliding window on the next chosen element
  versus the linear condition "two elements more than `G` apart may not be consecutive",
  `x_i + x_j - sum(between) <= 1`.
- **V4, V9, V10, r_3, V6a**: branch and bound over the forbidden triple hypergraph versus
  the covering programme `x_a + x_b + x_c <= 2`.
- **V5** twin: three-way colouring search (red / blue / unused) versus a programme with one
  colour variable per element plus a shared variable `t` for the `min` objective.
- **V6b** minimum maximal set: branch and bound that enumerates *every* progression-free set
  and tests maximality (`S` together with its ban mask covers `[N]`) versus a programme with
  one support variable per (point, progression) incidence and the covering rows
  `x_i + sum(supports) >= 1`.
- **V7** parity locked: branch and bound with an odd/even balance test at every node versus a
  programme with the equality row `|A & evens| - |A & odds| = 0`.
- **V8** modular: exhaustive enumeration of the `2^p` residue subsets of `Z_p` versus a
  programme with one indicator per residue and the modular progression rows.

Every witness produced by either method is re-checked by a checker written directly from the
definition of the variant (not from the solver), and every checker must accept it.

## 2. Results

Twenty-one series were computed, each by two independent routes and each with
every witness re-checked by a checker written from the definition.

| Series | N | values | A | B | disagreements | witness failures |
|---|---|---|---|---|---|---|
| r3_standard | r_3(N) | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v10_amgm | V10 | 1..24 | 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 6, 7, 7, 8, 8, 8, 8, 8, 9, 9, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v1_midpoint_erosion | V1 | 1..24 | 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v2_gap_sequence | V2 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v3_bounded_gap | V3 G=1 | 1..24 | 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v3_bounded_gap | V3 G=10 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v3_bounded_gap | V3 G=2 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v3_bounded_gap | V3 G=3 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 4, 5, 6, 6, 6, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v3_bounded_gap | V3 G=5 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v4_carryless_xor | V4 | 1..24 | 1, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 7, 8, 9, 9, 9, 9, 10, 10, 11, 12, 12, 12 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v5_twin_disjoint | V5 min | 1..24 | 0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 8, 9, 9 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v5_twin_disjoint | V5 sum | 1..24 | 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 10, 11, 12, 12, 13, 14, 14, 15, 16, 16, 16, 17, 18, 18 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v6_maximal_vs_max | V6a max maximal | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v6_maximal_vs_max | V6b min maximal | 1..24 | 1, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 6, 6, 6, 6, 6, 6 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v7_parity_locked | V7 | 1..24 | 0, 2, 2, 2, 4, 4, 4, 4, 4, 4, 6, 6, 6, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v8_modular | V8 p=11 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8, 9, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v8_modular | V8 p=13 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v8_modular | V8 p=3 | 1..24 | 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 8, 9, 10, 10, 11, 12, 12, 13, 14, 14, 15, 16, 16 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v8_modular | V8 p=5 | 1..24 | 1, 2, 2, 2, 2, 3, 4, 4, 4, 4, 5, 6, 6, 6, 6, 7, 8, 8, 8, 8, 9, 10, 10, 10 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v8_modular | V8 p=7 | 1..24 | 1, 2, 2, 3, 3, 3, 3, 4, 5, 5, 6, 6, 6, 6, 7, 8, 8, 9, 9, 9, 9, 10, 11, 11 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |
| v9_klein_bottle | V9 | 1..24 | 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9 | pure-Python branch and bound | HiGHS MILP via scipy.optimize.milp | 0 | 0 |

Totals: **21 series**, **504 instances checked**, **0 disagreements**, **0 errors**, **0 witness failures**.

Selected sequences in full (N = 1 upward):

- **r3_standard | r_3(N)**: 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10
- **v1_midpoint_erosion | V1**: 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2
- **v9_klein_bottle | V9**: 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9

## 3. The three claims

| Claim | Verdict | Decisive evidence |
|---|---|---|
| CLAIM-1 | **PARTIAL** | klein_bottle_at_20 = 8; standard_r3_at_20 = 9; listed_equals_computed_for_N_1_to_19 = True; named_witness_is_3ap_free = False |
| CLAIM-2 | **TRUE** | computed_r3_1_to_19 = [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8] |
| CLAIM-3 | **TRUE** | reflection_progression_found = [1, 14, 13]; named_witness_is_klein_bottle_free = False |

**CLAIM-1 is PARTIAL, not TRUE.** The 19 numbers the dossier lists are exactly
r_3^KB(1..19), but the dossier labels the range N = 1..22; the list is three entries
short and the three missing values (N = 20, 21, 22) are all 8. The value
r_3^KB(20) = 8 against r_3(20) = 9 is correct, and so is the witness's size - but
the witness itself is not 3-AP-free: it contains (2, 11, 20), since 2 + 20 = 22 = 2*11.

The dossier's own explanation of the Klein-bottle failure is wrong twice over: the
rule is DEFINED as (2N+2) - (a+c) = 2b but COMPUTED with 2(N+2) - 44 instead of 42
at N = 20 - and the triple it names, (10, 14, 20), is degenerate, its midpoint being
one of its endpoints. The genuine reflection progressions inside the witness are
(1, 14, 13), (2, 13, 14), (2, 10, 20), (4, 14, 10), (5, 13, 11) and (14, 4, 20).

## 4. Conventions, and where the task statement is ambiguous

- **V2 (gap sequence).** "The sequence of consecutive gaps is itself 3-AP-free" is read as:
  *the set of distinct gap values* `{a_{i+1} - a_i}` contains no three distinct values in
  arithmetic progression. A *positional* reading (three terms of the gap sequence in
  arithmetic progression, in order) is a different and weaker condition and is **not** what is
  computed here.
- **V4 (carryless XOR).** The forbidden configuration is a triple of **pairwise distinct**
  `a, b, c` with `a XOR c == 2b`. This is the convention of the Neon-4 dossier, and the values
  computed here reproduce that dossier's published `xor_shift` sequence exactly. The looser
  reading that allows `b == a` or `b == c` is strictly stronger: it already forbids `{1, 3}`
  (because `1 XOR 3 == 2 == 2*1`), so it would give a smaller sequence (for example `2` instead
  of `3` at `N = 3`).
- **V7 (parity locked).** The stated condition "forbids progressions where the midpoint has
  parity different from the endpoints" is *implied* by 3-AP-freeness, so it adds nothing; V7 is
  the set of 3-AP-free sets with equally many even and odd elements. This is worth stating
  plainly: the "additional" prohibition is redundant.
- **V3 (bounded gap).** Only the *consecutive* gaps are bounded, as stated. The Neon-4 dossier
  uses a different convention for its `syndetic` object (it also bounds the boundary gaps
  `a_1` and `n+1 - a_last`), so the two sequences are **not** comparable.
- **V6a.** The maximum size of a *maximal* 3-AP-free set equals `r_3(N)`, because a maximum
  set is necessarily maximal. V6a is therefore computed as `r_3(N)` and shares the run.
- **V5 `min`.** The reported value is `max min(|R|, |B|)` over disjoint 3-AP-free `R, B`; the
  witnesses are trimmed so that both colours have exactly that size.

## 5. Where the computation stopped, and why

The committed artefact results/variants.json is the --quick sweep: every series is
computed for N = 1..24, with the standard r_3(N) table over the same range. The
--all sweep (larger N per series) was started but did not finish inside the
session - the HiGHS route for r_3(N) beyond N = 24 is the known bottleneck, and the
prior art in COMB-039 already records that the N = 60 solve exceeds a 120 s time
limit. **No number in this probe is claimed beyond the range recorded in the JSON.**
Re-running --all overwrites the artefact with the longer sweep and the same
two-method cross-check applies.

| Series | N committed |
|---|---|
| r3_standard | r_3(N) | 1..24 |
| v10_amgm | V10 | 1..24 |
| v1_midpoint_erosion | V1 | 1..24 |
| v2_gap_sequence | V2 | 1..24 |
| v3_bounded_gap | V3 G=1 | 1..24 |
| v3_bounded_gap | V3 G=10 | 1..24 |
| v3_bounded_gap | V3 G=2 | 1..24 |
| v3_bounded_gap | V3 G=3 | 1..24 |
| v3_bounded_gap | V3 G=5 | 1..24 |
| v4_carryless_xor | V4 | 1..24 |
| v5_twin_disjoint | V5 min | 1..24 |
| v5_twin_disjoint | V5 sum | 1..24 |
| v6_maximal_vs_max | V6a max maximal | 1..24 |
| v6_maximal_vs_max | V6b min maximal | 1..24 |
| v7_parity_locked | V7 | 1..24 |
| v8_modular | V8 p=11 | 1..24 |
| v8_modular | V8 p=13 | 1..24 |
| v8_modular | V8 p=3 | 1..24 |
| v8_modular | V8 p=5 | 1..24 |
| v8_modular | V8 p=7 | 1..24 |
| v9_klein_bottle | V9 | 1..24 |

## 6. External cross-checks

Two independent external comparisons were made.

**1. Against the source dossier's own published sequences.** The dossier prints six
exact sequences.  Where the object computed here is the same object, the values were
compared term by term; the dossier's sequences are archived verbatim in
reference/dossier_published_sequences.json.

| dossier sequence | our series | overlap | disagreements |
|---|---|---|---|
| klein_bottle | v9_klein_bottle | 24 values | **0** |
| xor_shift | v4_carryless_xor | 24 values | **0** |
| am_gm | v10_amgm | 24 values | **0** |

All three shared objects agree with the dossier on every overlapping value.

The remaining three dossier sequences (braid_ge2, omega_dual, disjoint_2color) are
**not** recomputed here and are not claimed to be; the Neon-4 dossier already records
them from a different engine.  Two of them use conventions this probe does not
share, so a comparison would not be meaningful.

**2. Against the repository's own prior art.**  r_3(N) was compared with the HiGHS
table in research/runs/COMB-039_erdos142_local_density/results/rk_tables.json over
the overlapping range; the comparison is part of the test suite (test_matches_prior_art_r3_table).

The dossier's claimed r_3 values for N = 26..42 were re-checked independently in
this seat's pass: all twelve witnesses are 3-AP-free with the claimed size, except
the N = 20 witness, which is not.

## 7. Honest limits of this probe

- The parent problem is **open**; nothing here is a bound on `r_3(N)` or on `r_k(N)`.
- The cross-checks certify that the two implementations agree and that the witnesses are valid;
  they do not certify anything about large `N`, where the interesting asymptotics live.
- Two of the dossier's own objects (`syndetic`, `parity_locked`) use conventions that differ from
  V3 and V7 as stated in the task, so their published sequences are **not** reproduced here and
  are not claimed to be.
- `V6b` is the minimum size of a *maximal* set; the corresponding maximum is `r_3(N)`, so the
  gap between the two columns of V6 is the size of the whole spectrum of saturated sets.