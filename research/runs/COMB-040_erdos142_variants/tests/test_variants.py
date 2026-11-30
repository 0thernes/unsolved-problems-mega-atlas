# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""Tests for the Erdos #142 variant computations (COMB-040).

    python -m pytest research/runs/COMB-040_erdos142_variants/tests -v

The tests are deliberately fast: they re-derive a small prefix of every series with
both methods, re-verify every witness stored in results/variants.json, pin the
committed sequences, and pin the three claim verdicts.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path
from typing import Any, cast

import pytest

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
sys.path.insert(0, str(RUN))

import variants as V  # noqa: E402

RESULTS = RUN / "results" / "variants.json"


def _load() -> dict[str, Any]:
    return cast(dict[str, Any], json.loads(RESULTS.read_text(encoding="utf-8")))


def test_results_file_exists() -> None:
    assert RESULTS.is_file(), "results/variants.json is missing; run verify_variants.py --all"


def test_every_series_has_two_methods_and_no_disagreement() -> None:
    data = _load()
    assert data["series"], "no series recorded"
    for key, record in data["series"].items():
        assert record["disagreements"] == 0, f"{key}: method disagreement"
        assert record["witness_failures"] == 0, f"{key}: invalid witness"
        assert record["errors"] == 0, f"{key}: computation error"
        assert record["method_a"]["values"] == record["method_b"]["values"], f"{key}: method tables differ"


def test_stored_witnesses_are_valid() -> None:
    """Every witness in the JSON is re-checked with the checker of its own variant."""
    data = _load()
    series_by_key = {f"{s.variant} | {s.label}": s for s in V.build_series()}
    for key, record in data["series"].items():
        series = series_by_key[key]
        for n_text, witness in record["witnesses"].items():
            n = int(n_text)
            outcome = V.VariantOutcome(
                value=record["values"][n_text],
                witness=witness,
                extra=cast(dict[str, int], record.get("extra", {}).get(n_text, {})),
            )
            assert series.checker(n, outcome), f"{key} at N={n}: witness rejected by its own checker"


def test_small_prefix_is_reproduced_by_both_methods() -> None:
    """Re-derive N = 1..12 for every series with both methods and compare with the file."""
    data = _load()
    for series in V.build_series():
        key = f"{series.variant} | {series.label}"
        record = data["series"][key]
        for n in range(1, 13):
            outcome_a = series.method_a(n)
            outcome_b = series.method_b(n)
            assert outcome_a.value == outcome_b.value, f"{key} N={n}: methods disagree"
            assert record["values"][str(n)] == outcome_a.value, f"{key} N={n}: file disagrees"
            assert series.checker(n, outcome_a), f"{key} N={n}: method A witness invalid"
            assert series.checker(n, outcome_b), f"{key} N={n}: method B witness invalid"


def test_committed_sequences_are_pinned() -> None:
    """The committed sequences are pinned so that a silent change is caught."""
    data = _load()
    expected = {
        "r3_standard | r_3(N)": [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9],
        "v1_midpoint_erosion | V1": [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        "v2_gap_sequence | V2": [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8],
        "v3_bounded_gap | V3 G=1": [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        "v3_bounded_gap | V3 G=2": [1, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
        "v3_bounded_gap | V3 G=3": [1, 2, 2, 3, 4, 4, 4, 4, 4, 5, 6, 6, 6, 7, 7, 8, 8, 8, 8, 8],
        "v4_carryless_xor | V4": [1, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 7, 8, 9, 9, 9, 9, 10, 10],
        "v9_klein_bottle | V9": [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 8],
        "v10_amgm | V10": [1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 6, 7, 7, 8, 8, 8, 8, 8],
    }
    for key, prefix in expected.items():
        record = data["series"][key]
        got = [record["values"][str(n)] for n in range(1, 21)]
        assert got == prefix, f"{key}: committed prefix changed: {got}"


def test_claim_verdicts() -> None:
    data = _load()
    claims = data["claims"]
    assert claims["CLAIM-1"]["verdict"] == "PARTIAL"
    assert claims["CLAIM-2"]["verdict"] == "TRUE"
    assert claims["CLAIM-3"]["verdict"] == "TRUE"
    # CLAIM-1: the listed 19 values are exactly r3_KB(1..19) and the range label is short.
    assert claims["CLAIM-1"]["listed_equals_computed_for_N_1_to_19"] is True
    assert claims["CLAIM-1"]["klein_bottle_at_20"] == 8
    assert claims["CLAIM-1"]["standard_r3_at_20"] == 9
    # CLAIM-2: the standard table is reproduced exactly.
    assert claims["CLAIM-2"]["computed_r3_1_to_19"] == [1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8]
    # CLAIM-3: the named witness carries a reflection progression. The transcript singles
    # out (10, 14, 20), but that equation repeats an endpoint; the genuine triples in the
    # witness are (1, 14, 13), (2, 13, 14), (2, 10, 20), (4, 14, 10), (5, 13, 11) and
    # (14, 4, 20).
    assert claims["CLAIM-3"]["reflection_progression_found"] == [1, 14, 13]
    assert [2, 10, 20] in V.reflection_progressions(V.CLAIM1_STANDARD_WITNESS_20, 20)
    assert claims["CLAIM-3"]["named_witness_is_klein_bottle_free"] is False


def test_klein_bottle_sequence_matches_the_dossier_list() -> None:
    data = _load()
    record = data["series"]["v9_klein_bottle | V9"]
    kb = [record["values"][str(n)] for n in range(1, 23)]
    assert kb[:19] == V.CLAIM1_KLEIN_SEQUENCE
    assert kb[19:] == [8, 8, 8]


def test_named_witness_is_not_klein_bottle_free() -> None:
    witness = V.CLAIM1_STANDARD_WITNESS_20
    # The transcript's own witness is NOT 3-AP-free: it contains (2, 11, 20), since
    # 2 + 20 = 22 = 2 * 11. The value r_3(20) = 9 is right; the witness offered as
    # evidence is not.
    assert not V.is_ap_free(witness)
    assert not V.is_klein_free(witness, 20)
    assert V.reflection_progression(witness, 20) is not None
    triples = V.reflection_progressions(witness, 20)
    assert [2, 10, 20] in triples
    assert len(triples) == 6


def test_erosion_fixpoint_is_ap_free_and_replayed() -> None:
    for n in (1, 2, 5, 17, 40, 60):
        items_a, rounds_a = V.midpoint_erosion_sets(n)
        items_b, rounds_b = V.midpoint_erosion_bits(n)
        assert items_a == items_b
        assert rounds_a == rounds_b
        assert V.is_ap_free(items_a)


PRIOR_ART = RUN.parent / "COMB-039_erdos142_local_density" / "results" / "rk_tables.json"


def test_matches_prior_art_r3_table() -> None:
    """Our r_3(N) agrees with the repository's own prior art (COMB-039, HiGHS MILP)."""
    if not PRIOR_ART.is_file():
        pytest.skip("prior-art table rk_tables.json is not present")
    data = _load()
    record = data["series"]["r3_standard | r_3(N)"]
    prior = json.loads(PRIOR_ART.read_text(encoding="utf-8"))["r"]["k=3"]
    compared = 0
    # The committed artefact is the --quick sweep, so compare only the overlap.
    for n_text, value in prior.items():
        if n_text not in record["values"]:
            continue
        assert record["values"][n_text] == value, f"r_3({n_text}) differs from the prior art"
        compared += 1
    assert compared >= 20


def _brute_force_max(n: int, admissible) -> int:
    """Largest admissible subset of [n] by complete enumeration of all 2^n subsets."""
    best = 0
    for mask in range(1 << n):
        items = [i + 1 for i in range(n) if (mask >> i) & 1]
        if admissible(items):
            best = max(best, len(items))
    return best


def _brute_force_twin(n: int) -> tuple[int, int]:
    """(max |R| + |B|, max min(|R|, |B|)) by complete enumeration of the 3^n colourings."""
    best_sum = 0
    best_min = 0
    for assignment in itertools.product((0, 1, 2), repeat=n):
        red = [i + 1 for i, a in enumerate(assignment) if a == 1]
        blue = [i + 1 for i, a in enumerate(assignment) if a == 2]
        if not V.is_ap_free(red) or not V.is_ap_free(blue):
            continue
        best_sum = max(best_sum, len(red) + len(blue))
        best_min = max(best_min, min(len(red), len(blue)))
    return best_sum, best_min


def _brute_force_min_maximal(n: int) -> int:
    """Smallest maximal 3-AP-free subset of [n] by complete enumeration."""
    best = n + 1
    for mask in range(1 << n):
        items = [i + 1 for i in range(n) if (mask >> i) & 1]
        if not V.is_ap_free(items):
            continue
        if V.is_maximal_ap_free(items, n):
            best = min(best, len(items))
    return best


def test_brute_force_agrees_with_both_methods() -> None:
    """A third, completely independent method: complete enumeration of small instances."""
    data = _load()
    limit = 12
    expectations = {
        "r3_standard | r_3(N)": lambda n: _brute_force_max(n, V.is_ap_free),
        "v2_gap_sequence | V2": lambda n: _brute_force_max(n, lambda a: V.is_ap_free(a) and V.is_gap_sequence_free(a)),
        "v4_carryless_xor | V4": lambda n: _brute_force_max(n, V.is_xor_free),
        "v7_parity_locked | V7": lambda n: _brute_force_max(n, V.is_parity_locked),
        "v9_klein_bottle | V9": lambda n: _brute_force_max(n, lambda a: V.is_klein_free(a, n)),
        "v10_amgm | V10": lambda n: _brute_force_max(n, V.is_amgm_free),
    }
    for key, brute in expectations.items():
        record = data["series"][key]
        for n in range(1, limit + 1):
            assert record["values"][str(n)] == brute(n), f"{key} N={n}: brute force disagrees"
    for prime in (3, 5, 7):
        key = f"v8_modular | V8 p={prime}"
        record = data["series"][key]
        for n in range(1, limit + 1):
            brute_value = _brute_force_max(n, lambda a, p=prime: V.is_modular_free(a, p))
            assert record["values"][str(n)] == brute_value, f"{key} N={n}: brute force disagrees"
    for gap in (1, 2, 3):
        key = f"v3_bounded_gap | V3 G={gap}"
        record = data["series"][key]
        for n in range(1, limit + 1):
            brute_value = _brute_force_max(n, lambda a, g=gap: V.is_ap_free(a) and V.has_bounded_gap(a, g))
            assert record["values"][str(n)] == brute_value, f"{key} N={n}: brute force disagrees"
    # V5: the two-colour objectives.
    for key, index in (("v5_twin_disjoint | V5 sum", 0), ("v5_twin_disjoint | V5 min", 1)):
        record = data["series"][key]
        for n in range(1, 11):
            brute_value = _brute_force_twin(n)[index]
            assert record["values"][str(n)] == brute_value, f"{key} N={n}: brute force disagrees"
    # V6b: the smallest saturated set.
    record = data["series"]["v6_maximal_vs_max | V6b min maximal"]
    for n in range(1, 11):
        assert record["values"][str(n)] == _brute_force_min_maximal(n), f"V6b N={n}: brute force disagrees"
