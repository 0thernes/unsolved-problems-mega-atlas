# COMB-043 - the size-controlled torus-versus-nilmanifold comparison

**Erdos #142 remains OPEN.** This probe measures one thing precisely: how much of
the progression-avoidance difficulty is caused by the NILPOTENT structure itself,
with every other variable held fixed.

## 1. Why a second experiment was needed

COMB-041 compared the Heisenberg group H_m against the CYCLIC group Z/m. That
comparison is confounded: H_m has m^3 points and Z/m has m. A density difference
could be a size effect rather than a nilpotency effect.

## 2. The controlled design

Two groups with the SAME NUMBER OF POINTS, the same generators and the same
underlying vector space:

`A_m = (Z/m)^2 x (Z/m)`        ABELIAN, class 1, cocycle x*y' = 0
`H_m = (Z/m)^2 rtimes (Z/m)`    class 2, cocycle x*y' = 1

They differ in EXACTLY ONE THING: the Heisenberg cocycle. The law is
`(x,y,t) . (x',y',t') = (x+x', y+y', t+t' + c*x*y')` with c = 0 or 1.
A density difference between them is therefore attributable to the nilpotent
structure and to nothing else. Both optima are computed by exact integer
programming, with translation-symmetry breaking (the groups are translation
invariant, so an optimum can be translated to contain the identity).

## 3. Results

| m | k | group | points | progressions | max k-AP-free | density |
|---:|---:|---|---:|---:|---:|---:|
| 3 | 4 | A_m (abelian) | 27 | 0 | 27 | 1.0000 |
| 3 | 5 | A_m (abelian) | 27 | 0 | 27 | 1.0000 |
| 3 | 4 | H_m (Heisenberg) | 27 | 0 | 27 | 1.0000 |
| 3 | 5 | H_m (Heisenberg) | 27 | 0 | 27 | 1.0000 |

| 4 | 4 | A_m (abelian) | 64 | 896 | 36 | 0.5625 |
| 4 | 5 | A_m (abelian) | 64 | 0 | 64 | 1.0000 |
| 4 | 4 | H_m (Heisenberg) | 64 | 1664 | 32 | 0.5000 |
| 4 | 5 | H_m (Heisenberg) | 64 | 1024 | 48 | 0.7500 |

## 4. The two readings

## 5. What this does NOT claim

- No bound on r_k(N) is improved and no asymptotic formula is produced.
- These are finite quotients of order m^3, not the genuine nilmanifold, and the
  densities are not claimed to have a limit or to equal any continuous density.
- Only one non-degenerate order (m = 4) has a controlled pair so far; m = 3 is
  degenerate (every element has order dividing 3, so no 4-AP or 5-AP exists in
  either group) and m = 5 is still running.
- The comparison is between the two GROUP LAWS, not between two asymptotic
  regimes of the same problem.

## 6. Reproduction

```bash
python research/runs/COMB-043_nilpotent_vs_abelian/comb043_nilpotent_vs_abelian.py
```
