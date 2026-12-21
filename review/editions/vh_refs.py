"""List citations outside V-H and verify destinations in the assembled collection."""
import argparse
from bisect import bisect_right
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

FIELDS = ('target', 'source', 'reader_page', 'printed_page', 'kind', 'check', 'subject')
LOCAL = ('new:V-H:', 'leaf:VH:', 'heading:VH:', 'note:VH:', 'thm:VH:',
         'diag:VH:', 'eq:VH:', 'eq:V-H:')
LINK = re.compile(
    r'\\(hyperlink|hyperref|href|url|eqref|ref|autoref)\s*'
    r'(?:\{([^{}\n]+)\}|\[([^\]\n]+)\])')
SCOPE = re.compile(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}')
VOLUME = ('% BEGIN text/introduction.tex', '% BEGIN text/ch1.tex',
          '% BEGIN text/ch2.tex', '% BEGIN text/ch3_01_05.tex',
          '% BEGIN continuations/v28_iv1_intro_1_2.tex')
HEAD = re.compile(r'\\egasection\{§(\d+)|\\ega[ps]\{([\d.]+)\}')
NOTES = re.compile(r'\\(transnote|ednote|cmt|source|footnote)\s*(?=\{)')
NOTE_LABELS = dict(transnote='译注', ednote='编注', cmt='校记',
                   source='来源说明', footnote='脚注')


# The article has thirteen explicit cross-links in the author's own passages.
# Restrict their identifications to the collated context. Editorial links in
# notes take precedence. A change in context may therefore require review.
ORIGINS = [
    ('5', ('new:IV-12:12.1.1', 'new:IV-12:12.1.4'), '现在应用（IV', '法稿正文 F23'),
    ('5', ('new:IV-12:12.1.1', 'new:IV-12:12.1.4'), '有限表示，且相对于', '法稿正文 F23'),
    ('6', ('new:IV-13-15:15.6.3',), '现在只须应用', '法稿正文 F25'),
    ('8', ('new:IV-5:5.7.4',), '借助前述结果', '法稿删段 F32'),
    ('8', ('new:IV-5:5.7.4',), '我们得到下文的推论', '法稿页末移接语 F34'),
    ('8', ('new:IV-5:5.7.4',), '这很容易由', '法稿删段 F34'),
    ('8', ('heading:IV:3.4', 'heading:IV:5.12', 'heading:IV:5'),
     '这并不限制一般性', '法稿正文 F47，章次据内容暂定'),
    ('12', ('leaf:VS:F:95',), '第 16 节（补篇）', '法稿正文 F71，指向篇首'),
    ('12', ('leaf:VS:F:110',), '有利情形', '法稿正文 F71，指向相关条件'),
]
CONTEXT = re.compile(
    r'\\(?:egasection|ega[ps]|source)\{|\\subsection\*\{|\\textbf\{译者')


def read_ledger(path):
    mapping = {}
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = csv.DictReader(f)
        if tuple(rows.fieldnames or ()) != FIELDS:
            raise ValueError('unexpected ledger header')
        for r in rows:
            k = r['target']
            if (not k or k in mapping or None in r or None in r.values()
                    or not all(r[c] for c in ('source', 'kind', 'check', 'subject'))):
                raise ValueError(f'incomplete or duplicate ledger entry at line {rows.line_num}')
            p = r['reader_page']
            if p and (not p.isdecimal() or int(p) < 1):
                raise ValueError(f'invalid PDF page for {k}')
            if r['source'].endswith('.pdf') and not p:
                raise ValueError(f'missing PDF page for {k}')
            if '#page=' in k and k.rsplit('#page=', 1)[1] != p:
                raise ValueError(f'URL and cited page disagree for {k}')
            mapping[k] = r
    return mapping


def clean(s):
    # Preserve character positions, even for a percent after a TeX line break.
    def mask(m):
        return m[1] + ' ' * len(m[2])
    return re.sub(r'(?<!\\)((?:\\\\)*)(%[^\n]*)', mask, s)


def targets(tex):
    # Use the same part boundaries as volumes.py. TeX emits both explicit and
    # macro-generated destinations. Equation references use the LaTeX label.
    cuts = []
    for marker in VOLUME:
        if tex.count(marker) != 1:
            raise ValueError(f'expected a collection with exactly one {marker}')
        cuts.append(tex.index(marker))
    if cuts != sorted(cuts):
        raise ValueError('collection volumes out of order')
    c = clean(tex)
    explicit = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', c))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', c))
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        for n in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', c[a:b]):
            explicit[f'para:{i}:{n}'] += 1
    scope = list(SCOPE.finditer(c))
    parts = [m for m in scope if m[0].startswith(r'\renewcommand')]
    seen = Counter(m[1] for m in parts)
    if seen['V-H'] != 1 or seen['V-L'] != 1:
        raise ValueError('expected exactly one V-H and one V-L')
    for i, m in enumerate(scope):
        hi = scope[i+1].start() if i+1 < len(scope) else len(c)
        for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', c[m.end():hi]):
            explicit[f'new:{m[1]}:{n}'] += 1
    a, b = (next(m.start() for m in parts if m[1] == k) for k in ('V-H', 'V-L'))
    if a >= b:
        raise ValueError('V-H must precede V-L')
    return c[a:b], c.count('\n', 0, a), explicit, labels


def group(s, at):
    # One braced argument, allowing nested groups and escaped braces.
    while at < len(s) and s[at].isspace():
        at += 1
    if s[at:at+1] != '{':
        raise ValueError(f'expected a braced argument near offset {at}')
    depth = 1
    i = at + 1
    while i < len(s):
        if s[i] == '\\':
            i += 2
            continue
        if s[i] == '{':
            depth += 1
        if s[i] == '}':
            depth -= 1
            if depth == 0:
                return s[at+1:i], i + 1
        i += 1
    raise ValueError(f'unclosed argument at offset {at}')


def uses(s, line_offset, explicit, labels):
    lines = [0] + [m.end() for m in re.finditer('\n', s)]
    notes = []
    for m in NOTES.finditer(s):
        _, j = group(s, m.end())
        if m[1] == 'cmt':
            _, j = group(s, j)
        notes.append((m.start(), j, NOTE_LABELS[m[1]]))
    titles = iter(HEAD.finditer(s))
    title = next(titles, None)
    contexts = iter(CONTEXT.finditer(s))
    ctx = next(contexts, None)
    section, last, heading = '', '', ''
    for m in LINK.finditer(s):
        cmd = m[1]
        key = (m[2] or m[3]).replace(r'\#', '#')
        if key.startswith(LOCAL):
            continue
        while title and title.start() < m.start():
            if title[1]:
                section, last = title[1], ''
            else:
                last = title[2]
            title = next(titles, None)
        while ctx and ctx.start() < m.start():
            heading = ''
            if ctx[0].startswith((r'\subsection', r'\textbf')):
                fragment = group(s, s.index('{', ctx.start()))[0]
                if fragment.startswith('译者'):
                    heading = ' '.join(fragment.split())
            ctx = next(contexts, None)
        external = cmd in {'href', 'url'}
        if cmd in {'hyperlink', 'hyperref', 'href'}:
            text = group(s, m.end())[0]
        else:
            text = key
        n = bisect_right(lines, m.start())
        role = next((t for a, b, t in reversed(notes) if a < m.start() < b), '')
        line = s[lines[n-1]:lines[n] if n < len(lines) else len(s)]
        origin = role
        if not origin:
            for part, keys, phrase, name in ORIGINS:
                if section == part and key in keys and phrase in line:
                    origin = name
                    break
        if not origin:
            origin = '译者题下' if heading else '待判'
        table = explicit if cmd == 'hyperlink' else labels
        count = '' if external else table[key]
        yield dict(line_vh=n, column=m.start()-lines[n-1]+1, line_tex=line_offset+n,
                   section=section, preceding_number=last, note_macro=role,
                   origin=origin, editor_heading=heading,
                   command=cmd, display=' '.join(text.split()), hits=count, target=key)


def audit(tex, ledger):
    s, line, ht, labels = targets(tex)
    found = list(uses(s, line, ht, labels))
    all_keys = {r['target'] for r in found}
    bad = {r['target']: r['hits'] for r in found if r['hits'] not in (1, '')}
    stats = dict(
        uses=len(found), unique_targets=len(all_keys),
        urls=len({r['target'] for r in found if r['hits'] == ''}),
        by_source=dict(sorted(Counter(ledger[k]['source']
                                      for k in all_keys if k in ledger).items())),
        by_origin=dict(sorted(Counter(r['origin'] for r in found).items())),
        unlisted=sorted(all_keys - ledger.keys()),
        unused=sorted(ledger.keys() - all_keys),
        bad_target_counts=bad,
    )
    stats['ok'] = bool(found) and not (stats['unlisted'] or stats['unused'] or bad)
    return [{**r, **ledger.get(r['target'], {})} for r in found], stats


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--tex', type=Path, required=True, help='assembled collection TeX')
    arg.add_argument('--ledger', type=Path,
                     default=Path(__file__).with_name('vh-citations.csv'))
    arg.add_argument('--out', type=Path, required=True)
    arg.add_argument('--strict', action='store_true')
    opt = arg.parse_args()
    ledger = read_ledger(opt.ledger)
    raw = opt.tex.read_bytes()
    items, stats = audit(raw.decode('utf-8-sig').replace('\r\n', '\n'), ledger)
    stats['tex_sha256'] = sha256(raw).hexdigest()
    stats['ledger_sha256'] = sha256(opt.ledger.read_bytes()).hexdigest()
    opt.out.mkdir(parents=True, exist_ok=True)
    with (opt.out/'vh-citation-uses.csv').open('w', encoding='utf-8', newline='') as f:
        cols = ('line_vh', 'column', 'line_tex', 'section', 'preceding_number',
                'note_macro', 'origin', 'editor_heading', 'command', 'display', 'hits') + FIELDS
        writer = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
    summary = json.dumps(stats, ensure_ascii=False, indent=2)
    (opt.out/'vh-citation-report.json').write_bytes((summary + '\n').encode())
    print(summary)
    if opt.strict and not stats['ok']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
