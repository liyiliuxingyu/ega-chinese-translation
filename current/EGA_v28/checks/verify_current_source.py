#!/usr/bin/env python3
"""Verify exact edition-28 input changes, inheritance and stand-alone sources."""
from collections import Counter
from pathlib import Path
import argparse, hashlib, json, re, sys
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--reference-project',type=Path)
a=p.parse_args()
spec=json.loads((root/'checks/edition_plan.json').read_text())
def sha(f):
    with f.open('rb') as src: return hashlib.file_digest(src,'sha256').hexdigest()
pat=re.compile(r'^\s*\\input\{([^}]+)\}\s*(?:%[^\n]*)?$',re.M)
def walk(home,name,stack=()):
    assert name not in stack and (home/name).resolve().is_relative_to(home.resolve()),name
    children=pat.findall((home/name).read_text())
    return [name]+[x for s in children for x in walk(home,s if Path(s).suffix else s+'.tex',stack+(name,))]
for row in spec['inherited']:
    name,digest=row['path'],row['sha256']
    assert sha(root/name)==digest,name
    if a.reference_project: assert sha(a.reference_project/name)==digest,name
for row in spec['prior_metadata']:
    assert sha(root/'recollation'/'legacy_v27'/row['path'])==row['sha256'],row['path']
assert sha(root/'preamble.tex')==spec['preamble_sha256']
assert '\\documentclass[UTF8,a4paper]{ctexbook}' in (root/'preamble.tex').read_text()
old=spec['old_modules']; new=spec['new_modules']; base=spec['input_chains']
book=walk(root,'main.tex'); report=walk(root,'report.tex')
expect=[dict(zip(old,new)).get(n,n) for n in base['main.tex']]
j=expect.index(new[-2]); expect[j:j]=spec['formal_modules']
j=expect.index(new[-1]); expect[j:j]=[spec['front_insert']]
j=expect.index(new[-1])+1; expect[j:j]=spec['backmatter_insertions']
assert book==expect, 'book input order mismatch'
report_expected=base['report.tex'][:2]+spec['new_audits']+base['report.tex'][2:]
assert report==report_expected
for entry in ('main.tex','report.tex'):
    if a.reference_project: assert walk(a.reference_project,entry)==base[entry]
dot_modules = [f'continuations/v{26 if i < 73 else 27 if i < 77 else 28 if i < 88 else 18}_batch{i:03}.tex' for i in range(69,109)]
assert all(Counter(book)[name] == 1 for name in dot_modules)
# The original ten subsections contain 94 main numbered items plus nine subordinate items.
limits = (6, 9, 11, 7, 7, 5, 22, 7, 16, 4)
expected_items = [f'1.{section}.{n}' for section, limit in enumerate(limits, 1)
                  for n in range(1, limit+1)]
extra_items = ['1.4.3.1', '1.4.4.1', '1.4.7.1', '1.8.4.1', '1.8.4.2',
               '1.8.5.1', '1.8.7.1', '1.9.3.1', '1.9.3.2']
expected_items = sorted(expected_items+extra_items, key=lambda n: tuple(map(int, n.split('.'))))
actual_items = [number for name in spec['formal_modules'] for number in
                re.findall(r'\\ega[ps]\{(1\.[\d.]+)\}', (root/name).read_text())]
assert actual_items == expected_items, 'Unexpected formal IV.1 item order or coverage'

sys.path.insert(0,str(root))
from flatten_sources import expand
for entry,target in [('main.tex','single.tex'),('report.tex','report_single.tex')]:
    text=(root/target).read_text()
    assert expand(root/entry)==text and not re.search(r'\\(?:input|include)\{',text),target
result={'edition':28,'pass':True,'inherited_tex_identical':len(spec['inherited']),'formal_iv1_numbered_items':len(actual_items),'retained_previous_inputs':old,
        'replacement_inputs':new,'dot_each_exactly_once':40,'book_inputs_including_entry':len(book),
        'report_inputs_including_entry':len(report),'prior_metadata_retained':len(spec['prior_metadata']),
        'actual_base_directory_checked':bool(a.reference_project),'base_commit':spec['base_commit']}
(root/'checks/current_structure_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
