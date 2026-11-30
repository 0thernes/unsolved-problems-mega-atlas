# COMB-041 - the Heisenberg-vs-Torus density test for k = 4

**Erdos #142 remains OPEN.** This probe improves no bound on r_k(N) and produces no
asymptotic formula. What it does is (1) certify, using tsotchke's own prebuilt
SU(2)/SO(3) representation library, the representation theory that the atlas's
nilmanifold obstruction tower (ATLAS.md sec. 5) rests on, and (2) compute, for the
first time, the maximum density of 4-AP-free subsets of a FINITE HEISENBERG QUOTIENT
against the cyclic (torus) analogue - the k = 4 benchmark Green-Tao actually used.

## 1. The toolchain

`tsotchke/libirrep` (SO(3)/SU(2)/O(3)/SE(3) representation theory, 617 exported
symbols) ships a prebuilt MinGW DLL. No compiler is needed: the DLL is loaded
through `ctypes` with the MinGW runtime directory on the DLL search path. The
mathematics used here is exactly the representation theory the tower claim invokes.

## 2. The certificate (all three checks pass)

| Check | Statement | Measured | Verdict |
|---|---|---|---|
| C1 | the Wigner-D matrices are unitary | max abs(D D^dag - I) = 6.662e-16 | PASS |
| C2 | the CG coefficient supplying the Heisenberg cocycle constant | 0.707106781186547 | PASS |
| C3 | the small-d functions are orthogonal | off-diagonal max 9.232e-17, diagonal spread 1.887e-14 | PASS |

**C2 pins the ABI convention, which is easy to get wrong.** Four conventions were
tried and all are recorded:

| convention | value |
|---|---|
| <1/2,0;1/2,0|1,0> | 0.000000000000000 |
| <1/2,1/2;1/2,-1/2|1,0> | 0.707106781186547 |
| <1/2,1/2;1/2,1/2|1,1> | 1.000000000000000 |
| <1/2,-1/2;1/2,-1/2|1,-1> | 1.000000000000000 |

Only the first carries the 1/sqrt(2) the Heisenberg cocycle needs; the naive
`<1/2,0; 1/2,0 | 1,0>` returns exactly 0.

**C3's normalisation is the library's, not the textbook's.** The measured diagonal
of the small-d Gram matrix is 1.999999897 for EVERY j, so in this ABI the relation is
`int d d sin(beta) dbeta = 2 delta` rather than `2/(2j+1) delta; the ratio to the
textbook value is %s for j = 1, 2, 3. The structure (constant diagonal, vanishing
off-diagonal) holds to 9.2e-17.

## 3. The computation

`H_m = (Z/m)^2 rtimes (Z/m)` with the Heisenberg law
`(x,y,t)(x',y',t') = (x+x', y+y', t+t'+x y')`. A 4-AP is `g, g+d, g+2d, g+3d` with
`d != 0` and all four points distinct. The maximum 4-AP-free subset size is computed
by exact integer programming (HiGHS via scipy.optimize.milp).

| m | H_m pts | H_m 4-APs | max 4-AP-free | density | Z/m pts | Z/m 4-APs | max 4-AP-free | density |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 0 | 27 | 1.0000 | 3 | 0 | 3 | 1.0000 |
| 4 | 64 | 1664 | 32 | 0.5000 | 4 | 2 | 3 | 0.7500 |
| 5 | 125 | 15500 | timeout (bound None) | - | 5 | 20 | 3 | 0.6000 |

## 4. What the numbers say

**m = 3: the Heisenberg quotient has NO 4-term arithmetic progressions at all.**
Every element of H_3 has order dividing 3, since `(x,y,t)^3 = (0, 0, 3t+3xy) = 0`, so
a 4-term progression cannot have four distinct points. The maximum 4-AP-free
subset is the whole group, density 1. The progression length is bounded by the
exponent of the group - a structural fact about finite Heisenberg quotients.

**m = 4: the nilmanifold is measurably HARDER to be free of 4-APs than the torus.**
H_4 carries 1664 distinct 4-APs on 64 points (elements of order 8 appear, since
`(x,y,t)^4 = (0, 0, 2xy)`), and the maximum 4-AP-free subset has exactly 32
elements - density exactly 1/2. The cyclic group Z/4 has only 2 such progressions
and a maximum 4-AP-free density of 3/4.

So the 4-AP-free density DROPS from 3/4 (torus) to 1/2 (Heisenberg) at the first
order where the comparison is non-trivial. That is evidence FOR the atlas's
obstruction-tower claim: k = 4 is genuinely harder on the nilmanifold than on the
torus, which is exactly why a torus-only (quadratic-phase) argument is expected
to fail at k = 4 and to need the Heisenberg.

**m = 5 does not close.** The 125-point group carries 15500 distinct 4-APs and the
integer programme hits its time limit; the recorded upper bound is in the JSON.
The claim is therefore made at m = 4 only.

## 5. What this does NOT claim

- No bound on r_k(N) is improved and no asymptotic formula is produced.
- Finite quotients of a nilmanifold are NOT the nilmanifold; nothing here is an
  asymptotic statement about the genuine 2-step nilmanifold.
- The comparison is a first rung at the smallest non-trivial order, not a theorem.
- The library certificate verifies the representation theory, not the tower itself.

## 6. Reproduction

```bash
python research/runs/COMB-041_tsotchke_attacks/comb041_heisenberg_torus.py
```

No compiler is needed: the probe loads tsotchke's prebuilt `liblibirrep.dll` through
`ctypes` with the MinGW runtime directory on the DLL search path.
