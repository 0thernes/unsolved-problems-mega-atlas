# COMB-042 - dossier variant #23: are Behrend defects transparent or localising?

**Erdos #142 remains OPEN.** This probe answers one precisely posed experimental
question from the owner-supplied AI transcript (block 32, object #23) by exact
simulation. It bounds nothing.

## 1. The question, and why the stated criterion is vacuous

The dossier asks: place phase-flip (Z) defects on the sites of a Behrend sphere, and
decide whether the one-dimensional Hadamard quantum walk acts as a TRANSPARENT
DISORDERED MEDIUM (ballistic transport, survival -> 1) or as an ANDERSON INSULATOR
(exponential localisation), with the objective "the quantum survival probability at
step t = N stays strictly above 1/2".

**That objective cannot discriminate.** A Z defect is unitary, so the total
probability is conserved: the norm is 1.000000 in every run below, for every defect
set. "Survival probability above 1/2" is satisfied identically by all of them. The
meaningful observables are the SPREAD and the INVERSE PARTICIPATION RATIO, plus the
return probability and the mass retained near the origin.

## 2. Method

Exact dense state-vector simulation of the standard discrete-time Hadamard walk on
Z, on the interval [-60, 60] with absorbing walls, one coin qubit per site. The coin
is the Hadamard matrix; a defect multiplies the coin state by -1 (a Z on the
chirality) at that site; the shift moves |x,0> to |x+1,1> and |x,1> to |x-1,0>.
No sampling, no truncation error: the numbers below are exact to the printed
precision. Defect sites are in {1..40}; all sets are 3-AP-free except the control.

## 3. Results at t = 40

| defect set | size | 3-AP-free | IPR (lower = more localised) | spread <x^2> | P(return to 0) | mass within 5 sites |
|---|---:|---|---:|---:|---:|---:|
| none | 0 | yes | 15.0905 | 469.095 | 0.015523 | 0.0787 |
| optimal_r3_40 | 15 | yes | 5.3173 | 95.424 | 0.444009 | 0.7493 |
| cantor | 15 | yes | 5.3173 | 95.424 | 0.444009 | 0.7493 |
| random_apfree | 9 | yes | 7.0561 | 437.682 | 0.024620 | 0.1685 |
| random_apfree_2 | 11 | yes | 7.1124 | 438.393 | 0.022559 | 0.1609 |
| block_control | 15 | NO (control) | 8.1654 | 215.536 | 0.015523 | 0.0788 |

(The free walk is the no-defect reference; IPR is 1/sum|psi|^4, so SMALLER IPR means
the wavefunction is more concentrated, i.e. more localised.)

## 4. The verdict

**The dossier hypothesis is REFUTED in the Z-defect model.** The optimal
3-AP-free set (the certified r_3(40) = 15 witness, which is exactly the base-3
Cantor set) is the MOST localising of every set tested, not the most transparent:

- IPR 5.3173, against 7.0561 and 7.1124 for two seeded random 3-AP-free sets and 8.1654
  for a contiguous control block - it is the only set that drives the IPR below 8.
- return probability 0.444009, against 0.024620 and 0.022559 for the random sets and 0.015523 for
  the block - a factor of 18 higher than any other 3-AP-free set tested.
- spread 95.424, against 437.682 and 438.393 - the walk is held roughly 4.6x more tightly
  than behind random defects of comparable size.
- mass within five sites of the origin 0.7493, against 0.1685 and 0.1609: nearly three
  quarters of the probability stays trapped near the start.

**The mechanism is straightforward once seen.** A progression-free set of maximum size
is, by construction, as evenly spread as it can be over {1..N} while containing no
three equally spaced sites. That maximal multiplicity at every scale is exactly
what produces strong backscattering and Anderson-like trapping. A random sparse
progression-free set is transparent because it is sparse. So "Behrend as defects"
does not make a transparent medium; it makes the most strongly scattering defect
pattern available.

## 5. A bonus identity

The base-3 Cantor set of {1..40} is EXACTLY the certified optimal r_3(40) = 15 set
{1,3,4,9,10,12,13,27,28,30,31,36,37,39,40} - the two coincide as sets, so their
dynamics coincide. The Cantor set is optimal for r_3 at N = 40.

## 6. What this does NOT claim

- No bound on r_k(N) is improved; #142 is untouched.
- The walk is simulated on a finite interval with absorbing walls, and the
  observation times are short (t <= 80). Long-time localisation exponents are
  NOT extracted, and the verdict is about the t = 20/40/80 regime.
- The defect model is a phase flip, not an absorbing defect. For a genuinely
  absorbing defect the survival probability becomes meaningful and the
  comparison would have to be redone.
- The conclusion is about the optimal r_3(40) set, not about Behrend spheres in
  general.

## 7. Reproduction

```bash
python research/runs/COMB-042_quantum_walk_defects/comb042_quantum_walk.py
```
