# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
import json
import pathlib
import sys
import time
from typing import Any
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comb044_cocycle_ladder as M
RUN = pathlib.Path(__file__).resolve().parent
m = 5
runs_list: list[dict[str, Any]] = []
out: dict[str, Any] = {'generated': time.strftime('%Y-%m-%dT%H:%M:%S'), 'runs': runs_list}
for name, builder in (('A_m3_abelian', lambda: M.abelian(m, 3)), ('H_m3_heisenberg', lambda: M.heisenberg(m))):
    els, mul = builder()
    for k in (4, 5):
        cons = M.coset_constraints(els, mul, k)
        r = M.max_free_coset(len(els), cons, time_limit=1200.0)
        rec = {'m': m, 'name': name, 'k': k, 'points': len(els), **{kk: vv for kk, vv in r.items() if kk != 'constraints'}, 'constraints': r['constraints']}
        if r['size'] is not None:
            rec['density'] = r['size'] / len(els)
        runs_list.append(rec)
        (RUN / 'results' / 'comb044_m5.json').write_text(json.dumps(out, indent=1, default=str), encoding='utf-8')
        print('m=5 %-20s k=%d pts=%3d cons=%4d -> %s' % (name, k, len(els), r['constraints'], r['size'] if r['size'] is not None else ('timeout bound %s' % r.get('upper_bound'))), flush=True)
print('done')
