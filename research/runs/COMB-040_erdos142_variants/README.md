# Track B Probe #5 - `COMB-040`: Erdos #142 Variants

- **Atlas Problem ID:** `Erdos142.erdos_142` (asymptotic formula for `r_k(N)`; 10000 USD prize; status **OPEN**)
- **Epistemic Status:** **OPEN - the parent problem is untouched.** This probe computes and *cross-checks* ten
  finite variants of the progression-free extremal object and settles three numerical claims made by a source
  dossier.  No part of `r_k(N) ~ f_k(N)` is proved or improved.
- **Prior art in this repository:** `research/runs/COMB-039_erdos142_local_density/` (the `alpha_{k,D}` local density
  function, the HiGHS `r_k(N)` solver and the branch-and-bound device reused here).
- **AI Assistance Disclosure:** MiniMax Code (MCode), under the repository's `docs/AI_DISCLOSURE.md` policy;
  the human author retains sole accountability.

## What is computed

| Object | Definition | Two independent methods |
|---|---|---|
| `V1` | midpoint erosion of `[N]` (simultaneous deletion of every 3-AP midpoint) | set arithmetic / bitmask arithmetic |
| `V2` | 3-AP-free with a 3-AP-free set of consecutive gap values | branch and bound / HiGHS MILP with pair indicators |
| `V3` | 3-AP-free with every consecutive gap `<= G`, `G` in {1,2,3,5,10} | branch and bound / HiGHS MILP |
| `V4` | no pairwise distinct `a, b, c` with `a XOR c == 2b` | branch and bound / HiGHS MILP |
| `V5` | two disjoint 3-AP-free colours: maximise `|R| + |B|` and `min(|R|, |B|)` | two-colour branch and bound / HiGHS MILP |
| `V6` | maximum and minimum size of a maximal (saturated) 3-AP-free set | branch and bound / HiGHS MILP |
| `V7` | 3-AP-free with `|A & evens| = |A & odds|` | branch and bound / HiGHS MILP |
| `V8` | no 3-AP modulo `p`, `p` in {3,5,7,11,13} | residue-set enumeration / HiGHS MILP with residue indicators |
| `V9` | Klein bottle: no standard and no reflection-wrapped 3-term progression | branch and bound / HiGHS MILP |
| `V10` | no `a + c = 2b` and no `a * c = b^2` | branch and bound / HiGHS MILP |
| `r_3(N)` | the standard object, needed by the claims | branch and bound / HiGHS MILP |

## Files

- `variants.py` - the variant definitions, the two solvers per variant and the independent checkers.
- `verify_variants.py` - CLI runner (`--all`, `--quick`, `--variant`, `--n-max`); writes `results/variants.json`.
- `results/variants.json` - the computed values, the witnesses, the extra data and the cross-check counters.
- `NOTES.md` - the honest report: methods, N ranges, cross-check results and the claim verdicts.
- `tests/test_variants.py` - pytest suite that reproduces a prefix, re-verifies every witness and pins the verdicts.

## Reproduction

~~~bash
python research/runs/COMB-040_erdos142_variants/verify_variants.py --all   # ~20 min, writes results/variants.json
python research/runs/COMB-040_erdos142_variants/verify_variants.py --quick # N capped at 24, ~2 min
python -m pytest research/runs/COMB-040_erdos142_variants/tests -v
~~~

`verify_variants.py` exits non-zero if any method pair disagrees or if any witness fails its own checker.

## Known limits

- The N range differs per variant and is recorded in `results/variants.json` and in `NOTES.md`; the expensive
  series stop where the HiGHS integer programme or the branch and bound stops being affordable.
- `V2` is stated with the gap values read as a *set*; `NOTES.md` records the alternative reading.
- `V3` bounds only the *consecutive* gaps, as stated; the boundary gaps of the "syndetic" convention used by the
  Neon-4 dossier are not bounded here.
- Erdos #142 itself remains **OPEN**: nothing here improves a bound on `r_k(N)`.