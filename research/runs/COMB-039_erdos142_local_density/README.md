# Track B Probe #4 - `COMB-039`: Erdos #142 Local Density Function

- **Atlas Problem ID:** `Erdos142.erdos_142` (`r_k(N)` asymptotic formula; 10000 USD prize; status **OPEN**)
- **Epistemic Status:** **OPEN - the parent problem is untouched.** This probe computes and *certifies* a local
  auxiliary object (`alpha_{k,D}`, the maximal density of a set avoiding `k`-term progressions of common
  difference in a bounded set) and quantifies exactly how far that object is from resolving #142.
  It proves **no part** of `r_k(N) ~ f_k(N)`.
- **White Paper:** [`docs/ERDOS_142_LOCAL_DENSITY.md`](../../../docs/ERDOS_142_LOCAL_DENSITY.md)
- **AI Assistance Disclosure:** MiniMax Code (MCode), under the repository's `docs/AI_DISCLOSURE.md` policy;
  the human author retains sole accountability.

## What is computed

| Object | Definition | Status |
|---|---|---|
| `alpha_{k,D}` | max density of a set of integers with no `k`-term AP of common difference in `{1,...,D}` | exactly computed and certified |
| `cap_{k,D}(Z_p)` | largest `D`-avoiding subset of the cyclic group `Z_p` | exactly computed by integer programming |
| `r_k(N)` | max size of a `k`-AP-free subset of `[N]` | cross-validated by two independent methods |

## New results relative to the previously stored range

- `alpha_{3,D} = 6/19` for `D = 13, 14, 15, 16`
- `alpha_{4,D} = 6/11` for `D = 7, 8`
- `alpha_{5,6} = 11/17`
- Exact plateaus: `alpha_{3,.}` is constant on `D in [4,8]` and on `D in [13,16]`

## Independent confirmations

- All **24** previously stored certificates reproduced by a **new** solver, a **new** potential-certificate
  checker and a **new** witness checker.
- The **13** minimal difference families attaining exactly `4/9` and the **19** maximal families exceeding
  `4/9` recomputed independently and found **identical** to the stored lists, even though the two decision
  procedures differ (exact maximum cycle mean versus bounded-period witness search).
- All **50** stored interval optima, extension histograms and witnesses re-verified
  (`reference/verify_halves.py`).
- `r_k(N)` by HiGHS integer programming agrees with the stored branch-and-bound values; brute force over
  all `2^n` subsets agrees with the integer programme for every `k in {3,4,5}` and `n <= 16`.

## New findings

1. **Bounded-period witness search is unsound (Proposition 5).** For `D = 12` the exact density is
   `56/177`, but the best witness of period at most 40 has density `6/19`. The gap is
   `56/177 - 6/19 = 2/3363` (about `5.95e-4`). The optimum needs period **177**. The earlier
   short-witness search used periods `1..14`; it happened to give the right frontier for
   `{1,...,8}`, but the method is not sound in general.
2. **Three stored witnesses are valid but not tight.** `(2,3,4,7,8)`: `5/11` versus true `6/11`;
   `(2,3,6,7,8)`: `1/2` versus true `10/19` (period 14 versus 19); `(3,4,5,6,7,8)`: `5/11`
   versus true `6/11`. Better witnesses are supplied.
3. **Terminology collision (conflict).** O'Bryant's `r_{k,D}(N)` counts subsets with no `k`-term
   **polynomial** progression of degree at most `D` - a different object from this probe's
   `alpha_{k,D}`. The two coincide only at `D = 1`. This probe reserves `alpha_{k,D}`.

## Verification architecture

Three mutually independent routes plus two independent certificate checks:

- **M1** maximum cycle mean of the constraint graph (numpy tropical power iteration) with a potential certificate;
- **M2** integer programming over `Z_p` (HiGHS via `scipy.optimize.milp`) - shares no code with M1 and
  is expressed over a different mathematical object;
- **M3** linear-programming relaxation over `Z_p` - an upper bound on M2;
- **C1** the potential inequality re-checked on every edge by a checker that does not import the solver;
- **C2** the witness re-checked by brute force on a long finite segment, without modular reasoning.

## Reproduction

~~~bash
python research/runs/COMB-039_erdos142_local_density/mcode_verify.py --all   # full, includes the bounded-period sweep
python research/runs/COMB-039_erdos142_local_density/mcode_verify.py --quick # skips the slow sweep
python research/runs/COMB-039_erdos142_local_density/mcode_rk.py            # r_k(N) by MILP + cross-validation
python research/runs/COMB-039_erdos142_local_density/reference/verify_halves.py
~~~

`mcode_verify.py` exits non-zero on any disagreement.

## Known limits of this probe

- The exact route is bounded by the constraint-graph size: the largest graph computed here has
  **7316300** states, at `(k,D) = (5,6)`. Beyond that an upper bound is needed, not a value.
- The integer-programming route for `r_k(N)` does not scale far: the `k=3, n=60` solve exceeded a
  120 s HiGHS time limit. Timeouts are recorded explicitly as nulls, never silently dropped.
- No decay rate for `alpha_{k,D}` as `D -> infinity` is proved, and no converse to
  `r_k(N) <= N alpha_{k,D}` is proved. These are the two gaps that keep #142 open.
