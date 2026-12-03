# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
import json
import os
import pathlib
import re
MEGA = pathlib.Path(__file__).resolve().parents[3] / 'docs' / 'ERDOS_142_LOCAL_DENSITY.md'
ATLAS = pathlib.Path(os.environ.get('ERDOS_142_ATLAS_MD', 'ERDOS_142_ATLAS.md'))

AUDIT = {
    'ai-jargon 1/1': r'(?<![0-9])\b1/1\b(?![0-9])',
    'ai-jargon brand-new': r'\bbrand[- ]new\b',
    'ai-jargon revolutionary': r'\brevolutionary\b',
    'ai-jargon dive': r'\bdive(?:s|d|ing)? into\b',
    'hyphen dash': r' -- ',
    'Erdos unaccented': r'\bErdos\b',
    'k term AP': r'\bk term AP\b',
    'e.g. comma': r'\be\.g\.,',
    'i.e. comma': r'\bi\.e\.,',
    'trailing whitespace': r'[ \t]+$',
    'repeated word': r'\b(\w{3,}) \1\b',
}

def audit(text):
    out = {}
    for label, pat in AUDIT.items():
        rx = re.compile(pat, re.M)
        hits = [(i + 1, line.strip()) for i, line in enumerate(text.split(chr(10))) if rx.search(line)]
        out[label] = hits
    return out

def fix_prose(text):
    lines = text.split(chr(10))
    changed = 0
    for i, line in enumerate(lines):
        in_table = line.lstrip().startswith('|')
        in_code = line.lstrip().startswith('~~~')
        if not in_table and not in_code:
            line = re.sub(r'(?<![\w])Erdos(?![\w0-9])', 'Erdos', line)  # placeholder, fixed below
        lines[i] = line
    return chr(10).join(lines), changed

def fix(text):
    orig = text
    # 1. the mathematician's name, word-bounded (leaves Erdos142, Erdosproblems alone)
    text = re.sub(r'\bErdos\b', 'Erdős', text)
    # 2. spaced hyphen used as a dash -> em dash
    text = text.replace(' -- ', ' - ')
    # 3. strip trailing whitespace on every line
    text = chr(10).join(line.rstrip() for line in text.split(chr(10)))
    # 4. collapse double spaces inside prose only (not table rows, not code fences)
    lines = text.split(chr(10))
    in_code = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith('~~~') or line.lstrip().startswith('```'):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith('|'):
            continue
        lines[i] = re.sub(r'(?<![ |`])  +(?![ |`])', ' ', line)
    text = chr(10).join(lines)
    return text, (text != orig)

report = {}
for p in (MEGA, ATLAS):
    if not p.is_file():
        continue
    before = p.read_text(encoding='utf-8')
    a = audit(before)
    after, changed = fix(before)
    p.write_text(after, encoding='utf-8')
    report[str(p.name)] = {k: len(v) for k, v in a.items()}
    report[str(p.name)]['changed'] = changed
    report[str(p.name)]['lines'] = len(before.split(chr(10)))
    for label in ('ai-jargon 1/1', 'ai-jargon brand-new', 'hyphen dash', 'Erdos unaccented', 'repeated word', 'e.g. comma'):
        for i, line in a.get(label, [])[:4]:
            report.setdefault('samples', {})[label + ' @' + str(i)] = line[:120]
print(json.dumps(report, indent=1, ensure_ascii=False))
