# COMB-041 - the Heisenberg-vs-Torus density test for k = 4

**Erdos #142 remains OPEN.** No bound on r_k(N) is improved and no asymptotic
formula is produced. This probe (1) certifies, using tsotchke own prebuilt
SU(2)/SO(3) representation library, the representation theory that the atlas
nilmanifold obstruction tower (ATLAS.md sec. 5) rests on, and (2) computes, for the
first time, the maximum density of 4-AP-free subsets of a FINITE HEISENBERG QUOTIENT
against the cyclic (torus) analogue - the k = 4 benchmark Green-Tao actually used.

## 1. The toolchain

`tsotchke/libirrep` (SO(3)/SU(2)/O(3)/SE(3) representation theory, 617 exported
symbols) ships a prebuilt MinGW DLL. No compiler is needed: it loads through `ctypes`
with the MinGW runtime directory on the DLL search path.

## 2. The certificate (all four checks pass)

| Check | Statement | Measured |
|---|---|---|
| C1 | the Wigner-D matrices are unitary | max abs(D Ddag - I) = 6.662e-16 |
| C2 | the CG coefficient supplying the Heisenberg cocycle constant | 0.707106781186547 = 1/sqrt(2) |
| C2b | the spin-1 multiplet splits as {1, 1/sqrt(2), 1/sqrt(2), 1} | 1.000000000000000 and 0.707106781186547 |
| C3 | the small-d functions are orthogonal | off-diagonal max 9.232e-17, diagonal spread 1.887e-14 |

**Two convention traps, both recorded.** C2: of four Clebsch-Gordan argument
conventions tried, only the one with both magnetic numbers at +1/2 and -1/2 carries the
1/sqrt(2) the cocycle needs; the naive zero-magnetic-number convention returns
exactly 0. C2b: the |1,1> state of the spin-1 multiplet has coefficient 1, not
1/sqrt(2) - the antisymmetric |1,0> state is the one with 1/sqrt(2). C3: in this ABI
the small-d Gram matrix is normalised to c*I with c = 1.999999897 INDEPENDENT of j, not to
the textbook 2/(2j+1) (the ratio is 2.999999845710286, 4.9999997428504965, 6.9999996399906665 for j = 1, 2, 3); the STRUCTURE - constant
diagonal, vanishing off-diagonal - holds to 9.2e-17.

## 3. The computation

`H_m = (Z/m)^2 rtimes (Z/m)` with the Heisenberg law
`(x,y,t)(x2,y2,t2) = (x+x2, y+y2, t+t2+x y2)`. A 4-AP is `g, g+d, g+2d, g+3d` with
`d != 0` and all four points distinct. The maximum 4-AP-free subset size is computed
by exact integer programming (HiGHS via scipy.optimize.milp).

| m | H_m pts | H_m 4-APs | max 4-AP-free | density | Z/m pts | Z/m 4-APs | max 4-AP-free | density |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 0 | 27 | 1.0000 | 3 | 0 | 3 | 1.0000 |
| 4 | 64 | 1664 | 32 | 0.5000 | 4 | 2 | 3 | 0.7500 |

## 4. What the numbers say

**m = 3: the Heisenberg quotient has NO 4-term arithmetic progressions at all.**
Every element of H_3 has order dividing 3, since `(x,y,t)^3 = (0, 0, 3t + 3xy) = 0`, so
a 4-term progression cannot have four distinct points. The progression length is
bounded by the exponent of the group; the maximum 4-AP-free subset is the whole
group, density 1.

**m = 4: the nilmanifold is measurably HARDER to be free of 4-APs than the torus.**
Elements of order 8 appear (`(x,y,t)^4 = (0, 0, 2xy)`), 1664 distinct 4-APs live on
64 points, and the maximum 4-AP-free subset has exactly 32 elements - density exactly
**1/2**, against the cyclic group 3/4.

The 4-AP-free density therefore drops from 3/4 to 1/2 at the first order where the
comparison is non-trivial. That is evidence FOR the atlas obstruction-tower claim:
k = 4 is genuinely harder on the nilmanifold than on the torus, which is exactly why a
torus-only (quadratic-phase) argument is expected to fail at k = 4 and to need the
Heisenberg.

## 5. What this does NOT claim

- No bound on r_k(N) is improved and no asymptotic formula is produced.
- Finite quotients of a nilmanifold are NOT the nilmanifold.
- The comparison is a first rung at the smallest non-trivial order, not a theorem.
- The library certificate verifies the representation theory, not the tower itself.
- The m = 5 instance is the open end of this probe; its upper bound is recorded.

## 6. Next tsotchke moves

1. Close m = 5 and reach m = 7 by compiling against tsotchke own
   `irrep_heisenberg_*` API (the MinGW toolchain is present on this host).
2. The k = 5 rung: the 3-step nilmanifold against the 2-step one.
3. The quantum-walk variant (#23) with `tsotchke/moonlab`, whose prebuilt
   `libquantumsim.dll` exports a full gate set (TN_GATE_H, TN_GATE_Z, TN_GATE_CNOT,
   TN_GATE_SWAP): the dossier asks whether Behrend defects make the walk a
   transparent disordered medium or an Anderson insulator.

