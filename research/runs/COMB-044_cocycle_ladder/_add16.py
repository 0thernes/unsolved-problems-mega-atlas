import pathlib
WP = pathlib.Path(r'Z:\unsolved-problems-mega-atlas\docs\ERDOS_142_LOCAL_DENSITY.md')
t = WP.read_text(encoding='utf-8')
sec = pathlib.Path(r'Z:\unsolved-problems-mega-atlas\research\runs\COMB-044_cocycle_ladder\_sec16.md').read_text(encoding='utf-8')
if '## 16. A better formulation' in t:
    print('already present')
elif '## 16. Statement of non-claims' in t:
    t = t.replace('## 16. Statement of non-claims', sec.rstrip() + '\n\n## 17. Statement of non-claims')
else:
    t = t.rstrip() + '\n\n' + sec
WP.write_text(t, encoding='utf-8')
print('section 16 appended')