"""Audit the split EGA I source, including R27's bilingual index and the R36 links.

Run from the repository root with --stage r36 or supply --tex EGA-I.tex.
No executable TeX is interpreted. The checks do not certify mathematical meaning.
"""
import argparse
import collections
import csv
import io
from pathlib import Path
import re

ORIGINAL_PAGES = list(map(int, """
5 11 11 11 12 13 14 15 17 19 20 21 21 23 23 23 25 28 29 30 33 34 35 35 35 39 40 42 44 44 45 47 48 53
54 55 55 56 57 58 58 59 60 60 62 66 68 69 72 75 77 79 80 80 83 84 90 92 93 96 97 97 98 101 101 103 104 104 104 108 111 114 117 118 119 119 122
124 125 126 127 127 131 132 135 136 140 140 143 144 147 150 152 155 155 158 161 163 164 164 165 168 169 169 171 172 174 176 179 180 180 182 183 185 186 188 193 194 198 201
204 206 207 209 212 215 217 219
""".split()))
# Index headings are numbered continuously within each section, except 0 §1 starts at 1.0.
SECTIONS = ((7, 2, 8, 4, 5, 7, 8), (7, 5, 7, 5, 5, 6, 4, 3, 6, 15))
FIXES = [('faisceau simple', 'I 7.3.5', '常层', '常值层'),
         ('isomorphisme canonique fonctoriel', 'I 10.10.2', '典范函子同构', '典范函子性同构')]


def require(test, *why):
    if not test:
        raise ValueError(why)


def fix_terms(path):
    """Optional one-time migration. Refuse changed, missing or duplicate rows."""
    orig = path.read_bytes()
    data = list(csv.reader(io.StringIO(orig.decode('utf-8-sig'), newline='')))
    new = orig
    for fr, loc, before, after in FIXES:
        rows = [r for r in data if r[0] == fr and r[2] == loc]
        require(len(rows) == 1 and rows[0][1] in (before, after), fr, loc, rows)
        if rows[0][1] == before:
            key = f'{fr},{before},{loc},'.encode()
            require(new.count(key) == 1, '请人工核对术语表', fr)
            new = new.replace(key, f'{fr},{after},{loc},'.encode())
    if new != orig:
        path.write_bytes(new)


def untex(t):
    t = re.sub(r'\\hyperlink\{[^{}]+\}\{([^{}]+)\}', r'\1', t)
    for a, b in [(r'\textsuperscript{1}', ''), (r'\frJ', '𝔍'), (r'\frX', '𝔛'),
                 (r'\frS', '𝔖'), (r'\OO', '𝒪'), (r'\Psi', 'Ψ'), (r'\psi', 'ψ'),
                 (r'\varphi', 'φ'), (r'\times', '×'), (r'\Spec', 'Spec'),
                 (r'\in ', '∈'), ('$', ''), ("'", '′')]:
        t = t.replace(a, b)
    return t.strip()


def table_rows(s, name, first, counts):
    body = s.split('% BEGIN '+name+'.tex', 1)[1].split(r'\end{longtable}', 1)[0]
    body = body.split(r'\bottomrule\endfoot', 1)[1]
    seen = collections.Counter()
    rows = []
    pg = None
    for line in body.splitlines():
        m = re.search(r'\\hypertarget\{orig:I:(\d+)\}', line)
        if m:
            pg = int(m[1])
            require(pg == first + len(seen), name, '分界页', pg)
        if '&' in line:
            line = line.removesuffix('[0.3em]')
            require(pg and line.endswith(r'\\') and r'\hyperlink{' in line, name, pg, line)
            seen[pg] += 1
            rows.append((pg, seen[pg], *line[:-2].rsplit('&', 1)))
    require(list(seen.values()) == counts, name, seen)
    return rows


def check_tables(s, terms, headings, revision):
    with terms.open(encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    require(rows[0] == ['法文', '中文', '所在条', '说明'], rows[0])
    for fr, loc, _, after in FIXES:
        require([r[1] for r in rows if r[0] == fr and r[2] == loc] == [after], fr, loc, after)
    glossary = [r for r in rows if re.fullmatch(r'I 原印 22[0-4] 第 \d+ 项|I 原印 219 第 \d+ 项', r[2])]
    require(len(glossary) == 254, '索引术语条数', len(glossary))
    symbols = table_rows(s, 'notation_index', 217, [44, 50])
    indexed = table_rows(s, 'terminology_index', 219, [43, 49, 52, 51, 51, 8])
    for pg, n, left, right in symbols + indexed:
        require(right[:2] in ('0，', 'I，'), pg, n, right)
        expected = '1' if right.startswith('I') else '0'
        require(all(d == expected for d in re.findall(r'\\hyperlink\{para:(\d):', right)), pg, n, right)
    for (pg, n, left, right), (fr, zh, loc, note) in zip(indexed, glossary):
        require(fr and loc == f'I 原印 {pg} 第 {n} 项', pg, n, loc)
        if (pg, n) == (223, 18):
            require(fr == 'Radical d’un anneau', pg, n, fr)
            if revision < 1373:
                # An old TeX file can be checked with the current glossary.
                require(zh in ('环的根', '环的雅各布森根'), pg, n, zh)
                zh = '环的根'
            else:
                require(zh == '环的雅各布森根', pg, n, zh)
        require(zh == untex(left.split(r'\quad')[0]), pg, n, zh, left)
        require(note.split('。')[0] == '原引 '+untex(right), pg, n, note, right)
    contents = table_rows(s, 'original_contents', 225, [34, 43, 43, 8])
    order = ['orig:I:5', 'orig:I:11'] + headings[0] + ['orig:I:79'] + headings[1]
    order += ['orig:I:bibliography', 'orig:I:217', 'orig:I:219']
    require(len(contents) == len(order) == len(ORIGINAL_PAGES) == 128, '目录条数')
    # Starting at row 53, R904, R908 and R912 paired the title with
    # the heading and the page number with the facsimile anchor.
    end = 104 if revision >= 912 else 95 if revision >= 908 else 66 if revision >= 904 else 52
    for j, ((pg, n, left, right), key, page) in enumerate(zip(contents, order, ORIGINAL_PAGES)):
        def links(t):
            return re.findall(r'\\hyperlink\{([^{}]+)\}', t)
        if 52 <= j < end:
            expected = [key], [f'orig:I:{page}']
        elif 52 <= j < 66:
            expected = [key], []
        else:
            expected = [], [key]
        require((links(left), links(right)) == expected and untex(right) == str(page),
                pg, n, key, page, left, right)
        if key.startswith('heading:'):
            token = re.search(r'§?(\d+(?:\.\d+)?)\\quad', left)
            require(token and token[1] == key.split(':')[-1], pg, n, key, left)
    return len(symbols), len(indexed), len(contents)


def audit(tex, terms):
    s = tex.split(r'\begin{document}', 1)[1]
    toc_start = s.index('% BEGIN original_contents.tex')
    ch0, ch1 = s.partition(r'\chapter{预备知识}')[2].split(r'\chapter{概形的语言}')
    chapters = [ch0, ch1.partition('% BEGIN notation_index.tex')[0]]
    explicit = re.findall(r'\\hypertarget\{([^{}]+)\}', s)
    entries = []
    headings = []
    tagged = []
    for c, body in enumerate(chapters):
        expected = []
        for i, last in enumerate(SECTIONS[c], 1):
            expected.append(f'heading:{c}:{i}')
            first = 0 if (c, i) == (0, 1) else 1
            expected.extend(f'heading:{c}:{i}.{j}' for j in range(first, last+1))
        heads = re.findall(r'\\(?:sub)?section[^\n]*?\\hypertarget\{(heading:[^{}]+)\}', body)
        require(heads == expected, c, '节、小节编号或顺序不符')
        headings.append(heads)
        # A cross-chapter reference either declares the other chapter or continues
        # an explicit group, for example (0, 4.4.3 and 4.4.3.1).
        for m in re.finditer(r'\\hyper(?:link\{(?:para|heading):|ref\[eq:)(\d):[\d.]+', body):
            if m[1] != str(c):
                left = body[max(0, m.start()-48):m.start()]
                lead = '0' if m[1] == '0' else 'I'
                pattern = (rf'(?<![0-9A-Za-z]){lead}，\s*$|(?:para|heading|eq):'+m[1] +
                           r':[\d.]+[}\]]\{[\d.]+\}[\s，、及与和或〕）]*$')
                require(re.search(pattern, left), '无章号的跨章引用', left, m[0])
        parents = []
        gaps = []
        heading = None
        prev = {}
        for m in re.finditer(r'\\hypertarget\{heading:\d:([\d.]+)\}|\\ega(?:par|statement)\{([\d.]+)\}', body):
            if m[1]:
                heading = m[1]
                continue
            num = m[2]
            require(heading and num.startswith(heading+'.'), c, heading, num)
            key = f'para:{c}:{num}'
            entries.append(key)
            parents.append(num)
            prefix, tail = num.rsplit('.', 1)
            j = int(tail)
            if not (c == 0 and num == '6.0') and j != prev.get(prefix, 0)+1:
                gaps.append(num)
            prev[prefix] = j
        require(gaps == (['6.7.8'] if c == 0 else ['5.1.9.2', '5.3.4']), c, '条号跳跃', gaps)
        require(len(parents) == (258 if c == 0 else 497), c, len(parents))
        pairs = re.findall(r'\\tag\{([^{}]+)\}\s*\\label\{([^{}]+)\}', body)
        for tag, key in pairs:
            require(key == f'eq:{c}:{tag}' and tag.rsplit('.', 1)[0] in parents, c, tag, key)
            tagged.append(key)
    # An equation and the following lemma share one series of four-part numbers.
    require('eq:1:5.1.9.1' in tagged and 'para:1:5.1.9.2' in entries, '式及引理 5.1.9')
    all_dest = explicit + entries
    require(len(set(all_dest)) == len(all_dest), '重复目标', collections.Counter(all_dest).most_common(1))
    require('para:1:3.2.9' in explicit, '缺少作者补条 3.2.9')
    require(len(tagged) == len(set(tagged)) == s.count(r'\tag{') == 79, '公式编号数量')
    require(tagged == re.findall(r'\\label\{(eq:[^{}]+)\}', s), '公式标签清单')
    links = collections.Counter()
    for m in re.finditer(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])\{', s):
        key = m[1] or m[2]
        kind = key.split(':', 1)[0]
        links[kind] += 1
        require(key in (all_dest if m[1] else tagged), '目标不存在', key)
        if kind in ('para', 'eq') or (kind == 'heading' and m.start() < toc_start):
            require(s.startswith(key.split(':')[-1]+'}', m.end()) or
                    (key == 'heading:1:8' and s.startswith('第一章第 8 节}', m.end())), '题号与链接不符', key, s[m.end():m.end()+18])
            chapter = re.search(r'(?<![A-Za-z0-9])(0|I)[，,]\s*$', s[max(0, m.start()-9):m.start()])
            if chapter:
                require(key.split(':')[1] == str(int(chapter[1] == 'I')), '章号有误', key)
    for kind, minimum in [('para', 2150), ('heading', 131), ('orig', 6), ('eq', 106)]:
        require(links[kind] >= minimum, '请复查链接减少的原因', kind, links[kind])
    bib = re.findall(r'\\bibitem\[(\d+)\]\{(b\d+)\}', s)
    require(bib == [(str(i), 'b'+str(i)) for i in range(1, 23)], '书目条号')
    cites = re.findall(r'\\cite\{([^{}]+)\}', s)
    require(set(cites) <= {k for _, k in bib}, '引文目标')
    require(not re.search(r'(?<!通)常层|典范函子同构', s), '旧译名仍在第一卷')
    require('通常层' in ch0 and '双函子同构' in ch0, '保留独立术语')
    edition = re.search(r'\\hypersetup\{pdftitle=\{代数几何基础·第一卷 R([0-9]+)\}', tex)
    require(edition, '第一卷校订号缺失，请提供带校订号的独立源码')
    revision = int(edition[1])
    counts = check_tables(s, terms, headings, revision)
    return dict(paragraphs=len(entries), added=1, equations=len(tagged),
                headings=sum(map(len, headings)), links=dict(links), bibliography=len(bib),
                citations=len(cites), notation=counts[0], terminology=counts[1], contents=counts[2])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument('--tex', type=Path, help='已装配的第一卷独立源码')
    choice.add_argument('--stage', help='从仓库现有阶段装配第一卷，默认最新阶段')
    parser.add_argument('--terms', type=Path, default=Path(__file__).with_name('terms.csv'))
    parser.add_argument('--fix-terms', action='store_true', help='只统一两项旧译名后再检查')
    args = parser.parse_args()
    if args.tex:
        tex = args.tex.read_text(encoding='utf-8')
    else:
        import build
        import volumes
        stage = args.stage or build.STAGES[-1]
        book = build.assemble(stage)[0]
        tex = next(volumes.split(book, stage))[1]
    if args.fix_terms:
        fix_terms(args.terms)
    print(audit(tex, args.terms))


if __name__ == '__main__':
    main()
