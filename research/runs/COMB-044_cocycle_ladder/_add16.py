# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
import pathlib
WP = pathlib.Path(__file__).resolve().parents[3] / 'docs' / 'ERDOS_142_LOCAL_DENSITY.md'
t = WP.read_text(encoding='utf-8')
sec = (pathlib.Path(__file__).resolve().parent / '_sec16.md').read_text(encoding='utf-8')
if '## 16. A better formulation' in t:
    print('already present')
elif '## 16. Statement of non-claims' in t:
    t = t.replace('## 16. Statement of non-claims', sec.rstrip() + '\n\n## 17. Statement of non-claims')
else:
    t = t.rstrip() + '\n\n' + sec
WP.write_text(t, encoding='utf-8')
print('section 16 appended')
