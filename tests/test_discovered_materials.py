# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""Discovered Materials Grand Challenges: three new problems, two aliases, one crosswalk."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from v2_loader import EXPLICIT_DUPLICATE_ALIASES, load_v2_master  # noqa: E402
import sync_external_registries as ser  # noqa: E402

CROSSWALK = ROOT / "data" / "external" / "discovered_materials" / "crosswalk.json"
ADDED = ("DM-002", "DM-003", "DM-004")
ALIASES = {"DM-001": "CM-001", "DM-005": "CM-064"}


def test_crosswalk_covers_five_challenges_without_duplicating_cuprates_or_heat():
    cw = json.loads(CROSSWALK.read_text(encoding="utf-8"))
    assert cw["prize_pool_usd_total"] == 1_000_000
    assert cw["submission_email"] == "grandchallenges@discoveredmaterials.com"
    assert cw["source_url"] == "https://discoveredmaterials.com/grand-challenges/"
    challenges = cw["challenges"]
    assert len(challenges) == 5
    assert [c["dm_id"] for c in challenges] == ["DM-001", "DM-002", "DM-003", "DM-004", "DM-005"]
    by_id = {c["dm_id"]: c for c in challenges}
    for dm_id, atlas_id in ALIASES.items():
        assert by_id[dm_id]["relation"] == "alias-of-existing"
        assert by_id[dm_id]["atlas_id"] == atlas_id
        assert EXPLICIT_DUPLICATE_ALIASES[dm_id] == atlas_id
    for dm_id in ADDED:
        assert by_id[dm_id]["relation"] == "added"
        assert by_id[dm_id]["atlas_id"] == dm_id
    slugs = [c["url"].rstrip("/").rsplit("/", 1)[-1] for c in challenges]
    target = next(t for t in ser.TARGETS if t["key"] == "discovered_materials")
    assert tuple(slugs) == tuple(target["challenge_slugs"])


def test_added_problems_are_classified_and_aliases_are_not_second_nodes():
    master_data = load_v2_master()
    df = master_data["df"]
    ids = set(df["id"])
    assert len(df) == 2006
    for dm_id in ADDED:
        assert dm_id in ids
        row = df.loc[df["id"] == dm_id].iloc[0]
        assert row["graph_degree"] >= 2
        assert row["verification_flag"] == "primary-registry-indexed"
        assert "discoveredmaterials.com/grand-challenges/" in row["registry_source"]
        assert "grandchallenges@discoveredmaterials.com" in row["registry_source"]
        assert "$1M total pool" in row["prize_or_initiative"]
    for alias, canon in ALIASES.items():
        assert alias not in ids and canon in ids
    cm001 = df.loc[df["id"] == "CM-001"].iloc[0]
    cm064 = df.loc[df["id"] == "CM-064"].iloc[0]
    assert "cuprate-superconductivity" in cm001["registry_source"]
    assert "interfacial-heat-transport" in cm064["registry_source"]
    assert "DM-002" in cm001["related_problem_ids"] and "DM-004" in cm001["related_problem_ids"]
    assert "DM-002" in cm064["related_problem_ids"]
    assert master_data["summary_stats"]["total_external_registries"] == 17
    assert master_data["summary_stats"]["duplicates_merged"] == 14


def test_owner_proposed_hodge_catalytic_candidates_are_labeled_and_linked():
    master_data = load_v2_master()
    df = master_data["df"]
    geom = df.loc[df["id"] == "GEOM-001"].iloc[0]
    space = df.loc[df["id"] == "CS-005"].iloc[0]
    assert "Hodge Conjecture" in geom["name"]
    for hid, pillar in (
        ("HCC-001", "Logic, Statistics & Computing"),
        ("HCC-002", "Pure Mathematics"),
        ("HCC-003", "Logic, Statistics & Computing"),
    ):
        row = df.loc[df["id"] == hid].iloc[0]
        assert row["macro_pillar"] == pillar
        assert row["verification_flag"] == "ai-assisted-editorial-synthesis"
        assert "Owner-proposed candidate" in row["registry_source"]
        assert "not taken from a published problem list" in row["registry_source"]
        assert row["graph_degree"] >= 2
        related = set(row["related_problem_ids"].split(","))
        assert "GEOM-001" in related and "CS-005" in related
        assert "doi:10.1016/j.tcs.2007.10.008" in row["ai_verification_nov2026"]
        assert "doi:10.1145/2591796.2591874" in row["ai_verification_nov2026"]
        assert "doi:10.1145/3618260.3649664" in row["ai_verification_nov2026"]
    assert "HCC-001" in geom["related_problem_ids"] and "HCC-002" in geom["related_problem_ids"]
    assert "HCC-001" in space["related_problem_ids"] and "HCC-003" in space["related_problem_ids"]
    assert master_data["summary_stats"]["total_problems"] == 2006
    assert master_data["summary_stats"]["total_graph_edges"] == 6136
    assert master_data["summary_stats"]["articulation_points"] == 0
    assert master_data["summary_stats"]["graph_bridges"] == 0


def test_discovered_materials_poll_target_is_in_the_offline_registry_report():
    report = ser.build_delta_report(live=False)
    keys = [r["key"] for r in report["registries"]]
    assert "discovered_materials" in keys
    assert report["live_targets_polled"] == 17
    assert report["committed_registries_indexed"] == 17
