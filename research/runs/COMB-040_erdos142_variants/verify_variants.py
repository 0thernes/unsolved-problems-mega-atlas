# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""CLI runner for the ten Erdos #142 variants and the three dossier claims.

    python verify_variants.py --all       # compute everything and write results/variants.json
    python verify_variants.py --quick     # same pipeline, N capped at 24 (fast smoke run)
    python verify_variants.py --variant v9_klein_bottle --n-max 30

For every series and every N the runner
  * computes the optimum with method A (pure-Python branch and bound / enumeration),
  * computes the optimum with method B (HiGHS integer programming),
  * cross-checks the two values (a disagreement is a hard failure),
  * re-verifies both witnesses with the checker of that variant, and
  * stores the values, the witnesses and the cross-check counters.

The run is deterministic: no randomness, no network, no wall-clock value is stored.
Exits non-zero if any method pair disagrees or any witness fails its checker.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import variants as V  # noqa: E402

RESULTS = HERE / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


CACHE: dict[tuple[int, int, int], tuple[V.VariantOutcome, V.VariantOutcome]] = {}


def _int_field(record: dict[str, object], key: str) -> int:
    """One integer counter of a series record."""
    value = record.get(key, 0)
    return value if isinstance(value, int) else 0


def _values_of(record: dict[str, object]) -> dict[str, int]:
    """The value table of one series record, typed as ints."""
    raw = record.get("values", {})
    if isinstance(raw, dict):
        return {str(k): int(v) for k, v in raw.items()}
    return {}


def run_series(series: V.Series, n_max: int) -> dict[str, object]:
    """Compute one series for N = 1..n_max with both methods and check everything.

    Results are cached per (method pair, N) so that a series which is mathematically
    identical to another one (V6a is r_3(N)) is not computed twice.
    """
    values: dict[str, int] = {}
    witnesses: dict[str, dict[str, list[int]]] = {}
    extra: dict[str, dict[str, int]] = {}
    method_a_values: dict[str, int] = {}
    method_b_values: dict[str, int] = {}
    disagreements: list[dict[str, object]] = []
    witness_failures: list[dict[str, object]] = []
    errors: list[dict[str, object]] = []
    started = time.time()
    for n in range(1, n_max + 1):
        key_id = (id(series.method_a), id(series.method_b), n)
        try:
            if key_id in CACHE:
                outcome_a, outcome_b = CACHE[key_id]
            else:
                outcome_a = series.method_a(n)
                outcome_b = series.method_b(n)
                CACHE[key_id] = (outcome_a, outcome_b)
        except Exception as exc:  # noqa: BLE001 - recorded, never hidden
            errors.append({"n": n, "error": f"{type(exc).__name__}: {exc}"})
            continue
        key = str(n)
        method_a_values[key] = outcome_a.value
        method_b_values[key] = outcome_b.value
        values[key] = outcome_a.value
        witnesses[key] = outcome_a.witness
        extra[key] = outcome_a.extra
        if outcome_a.value != outcome_b.value:
            disagreements.append({"n": n, "method_a": outcome_a.value, "method_b": outcome_b.value})
        for tag, outcome in (("A", outcome_a), ("B", outcome_b)):
            if not series.checker(n, outcome):
                witness_failures.append({"n": n, "method": tag, "witness": outcome.witness})
    return {
        "variant": series.variant,
        "label": series.label,
        "description": series.description,
        "n_range": [1, n_max],
        "values": values,
        "witnesses": witnesses,
        "extra": extra,
        "method_a": {"name": series.method_a_name, "values": method_a_values},
        "method_b": {"name": series.method_b_name, "values": method_b_values},
        "disagreements": len(disagreements),
        "disagreement_detail": disagreements,
        "witness_failures": len(witness_failures),
        "witness_failure_detail": witness_failures,
        "errors": len(errors),
        "error_detail": errors,
        "checked": n_max,
        "seconds": round(time.time() - started, 2),
    }


def write_payload(out_path: Path, report: dict[str, dict[str, object]],
                  claims: dict[str, dict[str, object]]) -> None:
    """Write the result file; called after every series so that a long run is never lost."""
    payload = {
        "schema": "erdos-142-variants/1",
        "generator": "verify_variants.py",
        "definitions_module": "variants.py",
        "series": report,
        "claims": claims,
        "summary": {
            "series_computed": len(report),
            "instances_checked": sum(_int_field(r, "checked") for r in report.values()),
            "total_disagreements": sum(_int_field(r, "disagreements") for r in report.values()),
            "total_witness_failures": sum(_int_field(r, "witness_failures") for r in report.values()),
            "total_errors": sum(_int_field(r, "errors") for r in report.values()),
        },
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + chr(10), encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--all", action="store_true", help="compute every series (default)")
    parser.add_argument("--quick", action="store_true", help="cap N at 24 for a fast smoke run")
    parser.add_argument("--variant", action="append", default=None, help="restrict to a variant key (repeatable)")
    parser.add_argument("--n-max", type=int, default=None, help="override the N range of every selected series")
    parser.add_argument("--out", default=None, help="output file (default results/variants.json)")
    args = parser.parse_args(argv)

    series_list = V.build_series()
    if args.variant:
        wanted = set(args.variant)
        series_list = [s for s in series_list if s.variant in wanted]
        if not series_list:
            parser.error("no series matches --variant")
    out_path = Path(args.out) if args.out else RESULTS / "variants.json"

    report: dict[str, dict[str, object]] = {}
    total_disagreements = 0
    total_witness_failures = 0
    total_errors = 0
    r3_values: dict[str, int] = {}
    klein_values: dict[str, int] = {}
    claims: dict[str, dict[str, object]] = {}
    for series in series_list:
        n_max = series.n_max if args.n_max is None else args.n_max
        if args.quick:
            n_max = min(n_max, 24)
        print(f"[{series.variant} / {series.label}] N = 1..{n_max}", flush=True)
        record = run_series(series, n_max)
        total_disagreements += _int_field(record, "disagreements")
        total_witness_failures += _int_field(record, "witness_failures")
        total_errors += _int_field(record, "errors")
        report[f"{series.variant} | {series.label}"] = record
        if series.variant == "r3_standard":
            r3_values = _values_of(record)
        if series.variant == "v9_klein_bottle":
            klein_values = _values_of(record)
        print(f"    values: {list(_values_of(record).values())}", flush=True)
        print(f"    disagreements: {record['disagreements']}, witness failures: {record['witness_failures']}"
              f" ({record['seconds']}s)", flush=True)
        write_payload(out_path, report, claims)

    if r3_values and klein_values:
        claims = V.evaluate_claims({int(k): v for k, v in r3_values.items()},
                                   {int(k): v for k, v in klein_values.items()})
        for name, verdict in claims.items():
            print(f"{name}: {verdict['verdict']}", flush=True)

    write_payload(out_path, report, claims)
    print(f"wrote {out_path}", flush=True)
    if total_disagreements or total_witness_failures or total_errors:
        print(f"FAILED: {total_disagreements} disagreements, {total_witness_failures} invalid witnesses,"
              f" {total_errors} errors", flush=True)
        return 1
    print("VERIFICATION PASSED", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
