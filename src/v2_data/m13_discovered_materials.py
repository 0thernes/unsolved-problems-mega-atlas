# SPDX-License-Identifier: CC-BY-4.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""Module 13: Discovered Materials Grand Challenges, plus three owner-proposed
Hodge–catalytic candidates.

Five open materials problems from https://discoveredmaterials.com/grand-challenges/
($1M total prize pool; submissions to grandchallenges@discoveredmaterials.com).
Statements for those five were taken from the index and the challenge pages
fetched 2026-12-03. Two are explicit aliases (DM-001 → CM-001, DM-005 → CM-064).
DM-002, DM-003, and DM-004 are new.

HCC-001, HCC-002, and HCC-003 are owner-proposed candidates. They are not
published open problems. Checked citations are written in each record.

Ratings are disclosed AI-assisted editorial estimates.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from v2_schema import P  # noqa: E402

CM = "Condensed Matter, Solid-State & Quantum Materials"
CHEM = "Chemistry, Catalysis & Molecular Sciences"
CS = "Computer Science, Complexity, Crypto & Info Theory"
GEOM = "Geometry & Topology"
_OWNER = (
    "Owner-proposed candidate, not an established literature problem and not an AI proof claim. "
    "Checked citations only: Buhrman, Cleve, Koucký, Loff, and Speelman, STOC 2014, "
    "doi:10.1145/2591796.2591874; Cook and Mertz, STOC 2024, doi:10.1145/3618260.3649664; "
    "Simpson, Theoretical Computer Science 392 (2008) 128–140, doi:10.1016/j.tcs.2007.10.008."
)
_OWNER_SRC = (
    "Owner-proposed candidate (Alexander Stephen Donahue, December 2026); "
    "not taken from a published problem list"
)

_PRIZE = "Discovered Materials Grand Challenges ($1M total pool across five open problems, opened Nov 2026)"
_AI = (
    "No accepted solution on the Discovered Materials challenge page fetched 2026-12-03; "
    "the challenge is listed Open. Scores are editorial estimates, not a Discovered Materials rating."
)
_INDEX = "https://discoveredmaterials.com/grand-challenges/"


def _src(slug: str) -> str:
    return (
        "Discovered Materials Grand Challenges "
        f"({_INDEX}{slug}/; opened Nov 2026; submissions: grandchallenges@discoveredmaterials.com)"
    )


PROBLEMS = [
    # Aliased onto CM-001. The loader keeps CM-001 and folds these links and this
    # registry citation into that record. Not a second cuprate problem.
    P(
        id="DM-001",
        name="A Predictive Theory of Cuprate Superconductivity",
        superdomain=CM,
        subdomain="Strongly Correlated Solids",
        problem_type="Fundamental Mystery",
        epistemic_class="Hybrid Formal-Empirical",
        year_formulated=1986,
        originator="J. Georg Bednorz & K. Alex Müller; prize challenge framed by Discovered Materials (Nov 2026), with comments from Andrew Millis & Inna Vishik",
        status_2026="Active Breakthroughs / Frontier",
        ai_verification_nov2026=_AI,
        registry_source=_src("cuprate-superconductivity"),
        core_question="Explain how superconductivity emerges from the cuprates' unusual normal state, and predict their phase diagram, including Tc(p), the d-wave gap, the pseudogap, and strange-metal transport, from one microscopic theory.",
        formal_expression="One microscopic Hamiltonian ⇒ Tc(p), Δ(k,T,p), A(k,ω), ρ(T,p), Cel, ρs, AF moment, S(q,ω), and charge correlations",
        diff=9,
        tract=7,
        impact=9,
        interdisc=8,
        bottleneck="Computational Complexity Barrier",
        approaches="A single parameterized microscopic Hamiltonian scored on the twelve experimental targets published with the challenge (phase diagram, gap symmetry and magnitude, pseudogap, T-linear resistivity, specific heat, superfluid density, antiferromagnetism, magnetic excitations, charge-density wave, and local pair density), separating fitted inputs from independent predictions",
        progress_2026="The challenge page (fetched 2026-12-03) lists the problem Open and asks for working code or reproducible derivations. This is the same open problem as CM-001, with the pseudogap and strange metal already cataloged as CM-005 and CM-004.",
        links=["CM-004", "CM-005", "DM-002", "DM-004", "CHEM-001"],
        industries="Power Grids, Fusion Magnets, MRI, Quantum Computing, Materials",
        scale="Atomic / Molecular",
        prize=_PRIZE,
        verif="Reproducible Laboratory Experiment",
        axis="Same cuprate-mechanism problem as CM-001, now with a public multi-observable prediction benchmark",
    ),
    P(
        id="DM-002",
        name="Interfacial Electrical Properties from Semiconductor Processing History",
        superdomain=CM,
        subdomain="Semiconductor Process Interfaces",
        problem_type="Hard Engineering Challenge",
        epistemic_class="Constructive-Technological",
        year_formulated=1965,
        originator="Bruce E. Deal & Andrew S. Grove; prize challenge framed by Discovered Materials (Nov 2026) with Tibor Grasser, Theresia Knobloch & Peter Schindler",
        status_2026="Active Breakthroughs / Frontier",
        ai_verification_nov2026=_AI,
        registry_source=_src("interfacial-electrical-properties"),
        core_question="Given starting materials, geometry, orientation, composition, doping, surface preparation, and the temperature and ambient history, can one computationally tractable framework predict oxide and interlayer thicknesses, composition profiles C(z), interface-trap density Dit(E), and fixed oxide charge Qf after growth, cooling, and annealing?",
        formal_expression="(materials, orientation, T(t), ambient) → (t_ox, C(z), D_it(E), Q_f) on Si/SiO2, Si nanosheets, SiC/SiO2, HfO2/SiO2/Si, and Ge/GeO2",
        diff=8,
        tract=7,
        impact=9,
        interdisc=8,
        bottleneck="Multiscale Coupling Complexity",
        approaches="Deal–Grove and stress-modified oxidation kinetics; oxygen and hydrogen transport through amorphous SiO2; carbon removal at SiC; interfacial SiO2 regrowth under high-k anneals; GeO desorption and selective SiGe oxidation; orientation-dependent Dit(E) and hydrogen passivation",
        progress_2026="The challenge page (fetched 2026-12-03) is Open. It asks one framework, with declared parameters, to reproduce Vitkavage, Irene & Massoud (J. Appl. Phys. 1990) on planar Si/SiO2 and then Si nanowires (Kao et al. 1988), SiC/SiO2 (Song et al. 2004), HfO2/SiO2/Si (Goncharova et al. 2011), and Ge/GeO2 plus SiGe (Wang et al. 2017; Rabie et al. 2005). This is not the thermal-boundary problem CM-064 and not bulk synthesizability CM-065.",
        links=["CM-064", "CM-065", "HW-001", "DM-003", "DM-004"],
        industries="Semiconductors, Chip Manufacturing, CMOS, Power Electronics, Materials",
        scale="Atomic / Molecular",
        prize=_PRIZE,
        verif="Working Engineering Prototype / Benchmark",
        axis="A known fab recipe versus predicting the electrical quality of the interface it grows",
    ),
    P(
        id="DM-003",
        name="Speed-Accuracy Barrier for Density-Functional Reaction Energetics",
        superdomain=CHEM,
        subdomain="Density-Functional Reaction Energetics",
        problem_type="Design / Optimization Frontier",
        epistemic_class="Hybrid Formal-Empirical",
        year_formulated=1965,
        originator="Walter Kohn & Lu Jeu Sham; prize challenge framed by Discovered Materials (Nov 2026) with Stefan Grimme",
        status_2026="Active Breakthroughs / Frontier",
        ai_verification_nov2026=_AI,
        registry_source=_src("speed-accuracy-barrier"),
        core_question="Can a more accurate exchange-correlation functional improve DFT predictions of reaction energies, activation barriers, binding energies, and bond-dissociation energies for atomic-layer and chemical-vapor deposition chemistry without giving up a cost comparable to PBE?",
        formal_expression="Minimize reaction-energy error (WTMAD-2 on GMTKN55; hidden CCSD(T)/CBS ALD-CVD suite) at a GPU cost reported relative to PBE",
        diff=8,
        tract=8,
        impact=9,
        interdisc=8,
        bottleneck="Computational Complexity Barrier",
        approaches="Jacob's ladder and range-separated hybrids; r2SCAN and related meta-GGAs; machine-learned functionals such as Skala (listed as still being evaluated on the challenge leaderboard); composite DFT plus coupled-cluster corrections where the cost stays near PBE",
        progress_2026="The challenge page (fetched 2026-12-03) is Open, with a provisional leaderboard (WTMAD-2, def2-QZVP, median of three runs) and a Docker harness (discoveredmaterials/grandchallenge-03:0.1) that scores a public GMTKN55 run and a hidden CCSD(T) complete-basis suite. Distinct from CHEM-001, which asks whether exact chemical accuracy is possible in polynomial time for strongly correlated molecules.",
        links=["CHEM-001", "CHEM-006", "CM-065", "HW-001", "DM-002"],
        industries="Semiconductors, Chemical Manufacturing, Catalysis, Battery Materials, Computational Chemistry",
        scale="Atomic / Molecular",
        prize=_PRIZE,
        verif="Computational / Algorithmic Demonstration",
        axis="Semi-local DFT cost versus coupled-cluster accuracy on reaction energies and barriers",
    ),
    P(
        id="DM-004",
        name="Tractable Electron-Lattice Dynamics of a Laser-Driven Real Material",
        superdomain=CM,
        subdomain="Driven Electron-Phonon Many-Body Dynamics",
        problem_type="Design / Optimization Frontier",
        epistemic_class="Hybrid Formal-Empirical",
        year_formulated=1962,
        originator="Leo P. Kadanoff & Gordon Baym; prize challenge framed by Discovered Materials (Nov 2026) with Felipe H. da Jornada",
        status_2026="Active Breakthroughs / Frontier",
        ai_verification_nov2026=_AI,
        registry_source=_src("tuning-materials-with-light"),
        core_question="Can one method, orders of magnitude faster than a direct Kadanoff–Baym nonequilibrium Green's function integration, compute what a laser pulse does to a real material when electron-electron, electron-phonon, and phonon-phonon scattering act together over experimentally relevant times?",
        formal_expression="Driven Kadanoff–Baym G^{R,<}(t,t') with e-e + e-ph + ph-ph  ⇒  E(t), quasiparticle populations, and pair correlations at NEGF-infeasible scales",
        diff=9,
        tract=5,
        impact=8,
        interdisc=8,
        bottleneck="Computational Complexity Barrier",
        approaches="Nonequilibrium Green's functions on small Hubbard clusters as an equation check; ab initio Boltzmann and semiconductor Bloch equations; time-dependent density-functional and GW plus electron-phonon methods; hierarchical equations and dynamical mean-field embeddings for dense carriers and excitons",
        progress_2026="The challenge page (fetched 2026-12-03) is Open. It asks for a model-system check on the Hubbard chain and ladder benchmarks of Schroedter, Bonitz & Joost (arXiv:2606.10773) and transfer to WSe2 exciton buildup (Madéo et al., Science 2020), graphite phonon populations (René de Cotret et al., Phys. Rev. B 2019), and driven MgB2 (Katsumi et al., Phys. Rev. Lett. 2025). Distinct from CM-046, which asks why hidden metastable phases form, and from CM-042, which asks whether light-induced superconductivity is genuine.",
        links=["CM-046", "CM-042", "CM-001", "CHEM-001", "DM-003"],
        industries="Ultrafast Spectroscopy, Photonics, Quantum Materials, Semiconductors, Optoelectronics",
        scale="Atomic / Molecular",
        prize=_PRIZE,
        verif="Computational / Algorithmic Demonstration",
        axis="Exact nonequilibrium Green's functions on a few sites versus a tractable theory of a driven crystal",
    ),
    # Aliased onto CM-064. Same interfacial heat-transport problem, with the
    # November 2026 benchmark folded into that record.
    P(
        id="DM-005",
        name="Predicting Heat Transport across Solid Interfaces",
        superdomain=CM,
        subdomain="Thermal & Interfacial Solid-State Physics",
        problem_type="Hard Engineering Challenge",
        epistemic_class="Constructive-Technological",
        year_formulated=1941,
        originator="Pyotr Kapitza; prize challenge framed by Discovered Materials (Nov 2026) with Andrew Kummel",
        status_2026="Active Breakthroughs / Frontier",
        ai_verification_nov2026=_AI,
        registry_source=_src("interfacial-heat-transport"),
        core_question="Predict the thermal boundary conductance G(T), and resistance RK(T) = 1/G(T), across specified solid-solid interfaces without fitting a conductance to each specimen, and beat the acoustic and diffuse mismatch models.",
        formal_expression="G(T) = 1/R_K(T) transferable across interfaces, strictly better than AMM (Little 1959) and DMM (Swartz & Pohl 1989)",
        diff=7,
        tract=9,
        impact=8,
        interdisc=7,
        bottleneck="Multiscale Coupling Complexity",
        approaches="Anharmonic phonon transmission beyond the acoustic and diffuse mismatch models; electron-phonon coupling on the metal side; crystalline interlayers such as TiC; adhesion-layer effects in metal/polymer/semiconductor stacks",
        progress_2026="The challenge page (fetched 2026-12-03) is Open. Reproduction targets are Al/Si and Al/GaN G(T) from Li et al. (Nat. Commun. 2022), the Cu/TiC/diamond conductance ratio from Chang et al. (ACS Appl. Mater. Interfaces 2019), and Au/PMMA/Si stacks from Sandell et al. (Nanomaterials 2020). This is the same open problem as CM-064.",
        links=["DM-002", "HW-005", "CM-059", "HUB:POST_MOORE"],
        industries="AI Data Centers, 3D Stacked Semiconductors, Thermal Management, Materials",
        scale="Atomic / Molecular",
        prize=_PRIZE,
        verif="Working Engineering Prototype / Benchmark",
        axis="Same Kapitza-conductance problem as CM-064, now with a public multi-interface G(T) benchmark",
    ),
    # Owner-proposed candidates. Not published open problems. They ask whether
    # catalytic register programs can meet Hodge-theoretic questions. The only
    # checked literature is named in each record.
    P(
        id="HCC-001",
        name="Owner-Proposed: Catalytic Search for Algebraic Cycles and Coniveau",
        superdomain=CS,
        subdomain="Catalytic Algorithms for Algebraic Cycles",
        problem_type="Design / Optimization Frontier",
        epistemic_class="Hybrid Formal-Empirical",
        year_formulated=2026,
        originator="Alexander Stephen Donahue (owner-proposed candidate, 2026). Not a published conjecture.",
        status_2026="Completely Open",
        ai_verification_nov2026=_OWNER,
        registry_source=_OWNER_SRC,
        core_question="On an explicit smooth projective variety, can catalytic register programs for matrix powering and polynomial evaluation over a period ring search for algebraic cycles, or test coniveau, in small clean space while restoring the catalytic memory?",
        formal_expression="Catalytic space (clean workspace s, restored tape c) decides cycle search or coniveau on an explicit variety via register programs for powering and polynomial evaluation over a period ring?",
        diff=9,
        tract=3,
        impact=6,
        interdisc=9,
        bottleneck="Mathematical Tools Missing",
        approaches="Catalytic space as defined by Buhrman, Cleve, Koucký, Loff, and Speelman (STOC 2014, doi:10.1145/2591796.2591874); Cook and Mertz, tree evaluation in space O(log n log log n) (STOC 2024, doi:10.1145/3618260.3649664); Simpson's observation that the Hodge conjecture would make algebraicity decidable (Theoretical Computer Science 392 (2008) 128–140, doi:10.1016/j.tcs.2007.10.008). No published catalytic algorithm for cycle search was found.",
        progress_2026="Owner-proposed candidate, December 2026. No direct Hodge-to-catalytic theorem is claimed. The nearest existing practice in this atlas is formal-methods auditing (AI-005, SUB-037): kernel checks and multi-kernel non-vacuity, not a geometric algorithm. GEOM-001 remains the Hodge conjecture and stays open.",
        links=["GEOM-001", "CS-005", "HCC-002", "HCC-003", "AI-005"],
        industries="Pure Mathematics, Formal Verification, Computational Complexity",
        scale="Scale-Invariant / Abstract Formal",
        prize="None. Owner-proposed candidate; no prize is attached.",
        verif="Computational / Algorithmic Demonstration",
        axis="Hodge-theoretic cycle search vs. catalytic register programs that must restore their memory",
    ),
    P(
        id="HCC-002",
        name="Owner-Proposed: Hodge Decidability with Catalytic Space Bounds",
        superdomain=GEOM,
        subdomain="Decidability of Hodge Classes",
        problem_type="Theoretical Unification",
        epistemic_class="Formal-Deductive",
        year_formulated=2026,
        originator="Alexander Stephen Donahue (owner-proposed candidate, 2026). Not a published conjecture.",
        status_2026="Completely Open",
        ai_verification_nov2026=_OWNER,
        registry_source=_OWNER_SRC,
        core_question="Can Simpson's observation — that the Hodge conjecture would make it decidable whether a given topological cycle on a smooth projective variety over the algebraic complex numbers is algebraic — be stated with an explicit catalytic space bound on the resulting procedure?",
        formal_expression="Hodge conjecture ⇒ a decision procedure for algebraicity of a given cycle, and that procedure lies in a stated catalytic-space class?",
        diff=9,
        tract=3,
        impact=6,
        interdisc=9,
        bottleneck="Conceptual / Paradigmatic Gap",
        approaches="Simpson, Algebraic cycles from a computational point of view, Theoretical Computer Science 392(1–3) (2008) 128–140, doi:10.1016/j.tcs.2007.10.008, states the decidability implication and suggests searching for algebraic representatives of known Hodge classes. Catalytic space is the Buhrman–Cleve–Koucký–Loff–Speelman model (STOC 2014, doi:10.1145/2591796.2591874). The space-bounded form is the owner's candidate, not Simpson's statement.",
        progress_2026="Owner-proposed candidate, December 2026. Simpson's 2008 implication is published; a catalytic space bound on it is not a published problem. This record does not assert that the Hodge conjecture is decided, and GEOM-001 stays open.",
        links=["GEOM-001", "CS-005", "HCC-001", "AI-005", "SUB-037"],
        industries="Pure Mathematics, Formal Verification, Computational Complexity",
        scale="Scale-Invariant / Abstract Formal",
        prize="None. Owner-proposed candidate; no prize is attached.",
        verif="Formal Mathematical Proof",
        axis="A published decidability implication of the Hodge conjecture vs. an unstated catalytic space bound",
    ),
    P(
        id="HCC-003",
        name="Owner-Proposed: Optimality of 3-Register Powering on Geometric Invariants",
        superdomain=CS,
        subdomain="Catalytic Register Powering",
        problem_type="Design / Optimization Frontier",
        epistemic_class="Formal-Deductive",
        year_formulated=2026,
        originator="Alexander Stephen Donahue (owner-proposed candidate, 2026). Not a published conjecture.",
        status_2026="Completely Open",
        ai_verification_nov2026=_OWNER,
        registry_source=_OWNER_SRC,
        core_question="When catalytic register programs compute powers that represent geometric invariants, such as period-matrix entries or coordinates of cycle classes, is a three-register bound on the exponent optimal?",
        formal_expression="For register programs in the catalytic model, is the best exponent computable with 3 registers optimal for geometric invariants, or do those invariants require more registers or more input accesses?",
        diff=8,
        tract=4,
        impact=5,
        interdisc=8,
        bottleneck="Mathematical Tools Missing",
        approaches="Register programs are part of the catalytic-space model of Buhrman, Cleve, Koucký, Loff, and Speelman (STOC 2014, doi:10.1145/2591796.2591874). Cook and Mertz (STOC 2024, doi:10.1145/3618260.3649664) use catalytic ideas for tree evaluation. No published theorem checked for this entry states that three registers are optimal for geometric invariants.",
        progress_2026="Owner-proposed candidate, December 2026. It asks an optimality question at the meeting point of catalytic powering and geometric invariants. It is not a claim that a three-register bound has been proved, and it does not retire CS-005 or GEOM-001.",
        links=["CS-005", "GEOM-001", "HCC-001", "AI-005"],
        industries="Computational Complexity, Pure Mathematics, Formal Verification",
        scale="Scale-Invariant / Abstract Formal",
        prize="None. Owner-proposed candidate; no prize is attached.",
        verif="Formal Mathematical Proof",
        axis="Field-element register powering vs. the same programs applied to geometric invariants",
    ),
]
