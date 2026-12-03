# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
import json
import pathlib
path = str(pathlib.Path(__file__).resolve().parent / "results" / "variants.json")
data = json.load(open(path, encoding="utf-8"))
out = []
for key, rec in data["series"].items():
    vals = [rec["values"][str(n)] for n in range(1, rec["n_range"][1] + 1)]
    s = ", ".join(str(v) for v in vals)
    if len(vals) > 40:
        s = ", ".join(str(v) for v in vals[:20]) + ", … , " + ", ".join(str(v) for v in vals[-10:])
    out.append(f"| {key} | {rec['n_range'][0]}..{rec['n_range'][1]} | {s} | {rec['disagreements']} | {rec['witness_failures']} | {rec['seconds']}s |")
print("\n".join(out))
print()
print("SUMMARY:", json.dumps(data["summary"]))
for name, c in data["claims"].items():
    print(name, c["verdict"])
