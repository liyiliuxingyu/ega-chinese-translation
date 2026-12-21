"""Rebuild the V-H contents and archive concordance from a verified source index."""
import argparse
import csv
import hashlib
import os
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

import vh_index

ROOT = Path(__file__).resolve().parent
BOOKS = ('F', 'M25', 'M24', 'E', 'P')
PLAN = 'note:VH:plan'
TARGETS = [f'heading:VH:{n}' for n in range(1, 16)] + ['note:VH:16:plan']
POSITION = re.compile(
    r'^\s*(\d+)\s+\[\s*XYZ\s+([.\d-]+)\s+([.\d-]+)\s+[^\]]*\]\s+'
    r'"((?:leaf|heading|note):VH:[^"]+)"', re.M)


def need(ok, message):
    if not ok:
        raise SystemExit(message)


def csv_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def positions(path):
    data = subprocess.check_output(['pdfinfo', '-dests', str(path.resolve())])
    loc = {}
    for n, x, y, name in POSITION.findall(data.decode('utf-8', 'replace')):
        if not name.startswith('leaf:VH:') and name not in [PLAN, *TARGETS]:
            continue
        need(name not in loc, f'Repeated PDF destination {name}')
        loc[name] = (int(n), x, y)
    return loc


def catalog(tex, table):
    raw = tex.read_text(encoding='utf-8-sig')
    text = raw.split(r'\renewcommand{\newscope}{V-H}', 1)[-1]
    text = text.split(r'\renewcommand{\newscope}{V-L}', 1)[0]
    text = re.sub(r'(?<!\\)%[^\n]*', '', text)
    head = r'\hypertarget{' + PLAN + '}{}'
    need(text.count(head) == 1, 'No unique plan anchor in TeX')
    before, body = text.split(head)
    need(r'\hypertarget{leaf:VH:F:1}{}' in before, 'Plan falls outside F1')
    block = body.split(r'\end{enumerate}', 1)[0]
    items = [s.strip() for s in block.split(r'\item ')[1:]]
    need(len(items) == len(table) == 16, 'Expected 16 plan items')
    offsets = []
    for i, (row, target) in enumerate(zip(table, TARGETS), 1):
        need(row['item'] == str(i) and row['destination'] == target, f'Bad plan row {i}')
        expected = r'\hyperlink{' + target + '}{' + row['plan'] + '}。'
        need(items[i-1] == expected, f'Different plan text or link for item {i}')
        mark = r'\hypertarget{' + target + '}{}'
        need(text.count(mark) == 1, f'No unique heading {target}')
        pos = text.index(mark)
        offsets.append(pos)
        if i < 16:
            title = r'\egasection{§' + str(i) + r'\quad ' + row['text'] + '}'
            left = text[text.rfind('\n', 0, pos) + 1:pos]
            need(left.endswith(title + r'\nobreak\kern-30pt') and
                 text.startswith(mark + r'\kern30pt\nobreak', pos),
                 f'Wrong title or vertical offset at {target}')
        else:
            need(row['text'] == '我还没有写第 16 目。' and text.startswith(mark + row['text'], pos),
                 'Item 16 must point to the author’s statement')
    need(offsets[:-1] == sorted(offsets[:-1]) and offsets[-1] < offsets[0],
         'Misplaced heading or item 16 note')


def source_index(args, loc, table):
    names = {f'leaf:VH:{k}:{n}' for k, ns in vh_index.RANGES.items() for n in ns}
    tags, context = vh_index.find_tex(args.tex)
    need(names == set(tags), 'TeX source targets differ from expected set')
    need(names | {PLAN, *TARGETS} == set(loc), 'PDF targets differ from expected set')
    pages = {}
    for row in csv_rows(args.index):
        k, n, dest = row['source_key'], int(row['reader_page']), row['target']
        need(dest == f'leaf:VH:{k}:{n}' and dest in names and (k, n) not in pages,
             f'Invalid or repeated index row {dest}')
        need(row['source'] == vh_index.NAMES[k] and row['evidence'] and
             row['status'] == '已定位' and row['start_check'] == '相符', f'Unverified {dest}')
        need(context[dest].startswith(row['start_needle'], int(row['start_offset'])) and
             tags[dest] == (row['part'], int(row['chapter_line']), int(row['chapter_column'])),
             f'Inconsistent TeX coordinates for {dest}')
        need(loc[dest] == (int(row['pdf_page']), row['pdf_x'], row['pdf_y']),
             f'Inconsistent PDF coordinates for {dest}')
        if k.startswith('M'):
            url = f'https://grothendieck.umontpellier.fr/{k[1:]}.pdf#page={n}'
            need(row['archive_url'] == url and
                 row['printed_page'] == ('馆方题页' if n == 1 else str(n-1)),
                 f'Incorrect archive record {dest}')
        pages[k, n] = row
    need(len(pages) == len(names), 'Incomplete source index')
    src = args.tex.read_text(encoding='utf-8-sig')
    body = src[src.index(r'\renewcommand{\newscope}{V-H}'):]
    for i, item in enumerate(table, 1):
        mark = r'\hypertarget{' + item['destination'] + '}{}'
        line = body.count('\n', 0, body.index(mark)) + 1
        for k in BOOKS:
            values = item[k].split()
            count = 0 if k == 'M24' and 12 <= i <= 15 else 2 if i == 7 and k in 'EP' else 1
            need(len(values) == count, f'Bad number of source pages for {k} item {i}')
            for value in values:
                need((k, int(value)) in pages, f'Missing witness {k} for item {i}')
            if not values:
                continue
            if i == 16:
                expected = [{'F': 1, 'M25': 3, 'M24': 3, 'E': 2, 'P': 2}[k]]
            elif i == 2 and k == 'M24':
                # The leaf label follows the title. The title is at the top of the image.
                expected = [10]
                need(0 < int(pages[k, 10]['chapter_line']) - line <= 5,
                     'M24:10 should begin just after the title of item 2')
            else:
                candidates = [(int(r['chapter_line']), n) for (b, n), r in pages.items()
                              if b == k and int(r['chapter_line']) <= line]
                last = max(candidates)[1]
                expected = [last-1, last] if count == 2 else [last]
            need(list(map(int, values)) == expected, f'Misplaced {k} witness for item {i}')
        need(item['E'] == item['P'], f'E and P must agree for item {i}')
        need(pages['F', int(item['F'])]['m25_page'] == item['M25'],
             f'Mispaired French witnesses for item {i}')
    return pages


def audit_links(pdf, positions_by_name, table):
    """Check the clickable area, target coordinates and printed headings with PDFium."""
    import ctypes as ct
    import unicodedata
    import pypdfium2 as pdfium
    from pypdfium2 import raw

    def compact(s):
        return ''.join(unicodedata.normalize('NFKC', s).split())

    def point(dest):
        x, y, z = ct.c_float(), ct.c_float(), ct.c_float()
        u, v, w = ct.c_int(), ct.c_int(), ct.c_int()
        args = [ct.byref(value) for value in (u, v, w, x, y, z)]
        if not raw.FPDFDest_GetLocationInPage(dest, *args) or not (u.value and v.value):
            return None
        return raw.FPDFDest_GetDestPageIndex(doc.raw, dest) + 1, x.value, y.value

    def match(p, q):
        return (p and p[0] == q[0] and abs(p[1] - float(q[1])) < 0.55 and
                abs(p[2] - float(q[2])) < 0.55)

    doc = pdfium.PdfDocument(pdf)
    try:
        plan_page, _, first_top = positions_by_name[PLAN]
        page = doc[plan_page - 1]
        text = page.get_textpage()
        pos, link = ct.c_int(), raw.FPDF_LINK()
        hits = []
        while raw.FPDFLink_Enumerate(page.raw, ct.byref(pos), ct.byref(link)):
            dest = raw.FPDFLink_GetDest(doc.raw, link)
            if not dest:
                action = raw.FPDFLink_GetAction(link)
                if action:
                    dest = raw.FPDFAction_GetDest(doc.raw, action)
            if not dest:
                continue
            where = point(dest)
            names = [key for key in TARGETS if match(where, positions_by_name[key])]
            if not names:
                continue
            box = raw.FS_RECTF()
            need(raw.FPDFLink_GetAnnotRect(link, ct.byref(box)), 'Missing plan link rectangle')
            words = text.get_text_bounded(box.left-1, box.bottom-1, box.right+1, box.top+1)
            hits.append((box.top, names, compact(words)))
        hits.sort(reverse=True)
        need(len(hits) == 16, f'Found {len(hits)} plan links')
        high = float(first_top)
        for i, (item, hit, key) in enumerate(zip(table, hits, TARGETS), 1):
            top, names, words = hit
            need(top < high and names == [key] and compact(item['plan']) in words,
                 f'Unexpected link {i}, text {words!r}, targets {names!r}')
            high = top
            n, x, y = positions_by_name[key]
            other = doc[n-1]
            try:
                lines = other.get_textpage().get_text_bounded(
                    0, float(y)-48, other.get_width(), float(y)+2)
                label = ('§' + str(i) if i <= 15 else '') + item['text']
                need(compact(label) in compact(lines), f'Destination {key} misses {label!r}')
            finally:
                other.close()
        return len(hits)
    finally:
        doc.close()


def write(args, table, pages, loc, checked):
    args.out.mkdir(parents=True, exist_ok=True)
    rel = quote(Path(os.path.relpath(args.pdf, args.out)).as_posix(), safe='/._-')
    report = args.out / 'vh-directory-links.md'
    ledger = args.out / 'vh-directory-jumps.csv'
    src = {p.resolve() for p in [args.pdf, args.tex, args.index, args.directory]}
    need(not src.intersection([report.resolve(), ledger.resolve()]), 'An output would overwrite an input')
    with args.pdf.open('rb') as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024*1024), b''):
            digest.update(block)

    def jump(label, number):
        return f'[{label}]({rel}#page={number})'

    def witnesses(key, seq):
        return '、'.join(f'[{n}]({pages[key,int(n)]["archive_url"]})' if key.startswith('M')
                        else n for n in seq.split()) or '—'

    first = loc[PLAN][0]
    records = []
    md = ['# 超平面截面与锥投影　目录及两份藏稿对照', '',
          jump('译本拟目', first) + '依照法稿。第 16 项转到作者谈及该目的原话。'
          '两份藏稿的数字指含馆方题页在内的文件页。F、E、P 依次为旧法稿、合编英本与单行英本。',
          '', '点击目题可到所用译本 PDF 的实际文件页，点击藏稿页次可到馆藏原件。'
          '页内跳转请用 PDF 中的拟目。', '',
          '|项|译本目题或说明|F|藏稿 25|藏稿 24|E|P|', '|---|---|---|---|---|---|---|']
    for row in table:
        n, x, y = loc[row['destination']]
        cols = [row['item'], jump(row['text'], n)] + [witnesses(k, row[k]) for k in BOOKS]
        md.append('|' + '|'.join(cols) + '|')
        records.append(dict(row, plan_page=first, pdf_page=n, pdf_x=x, pdf_y=y,
                            link_check='已核' if checked else '未测',
                            pdf_sha256=digest.hexdigest()))
    md += ['', '## 逐页对照', '',
           '每组先列馆藏原件的文件页次，后列该页所接译文的 PDF 文件页。'
           '题页、空白页、移录和重扫的区别详见逐页索引。', '']
    for k in ['M25', 'M24']:
        md += ['### 藏稿 ' + k[1:], '']
        pairs = []
        for n in vh_index.RANGES[k]:
            row = pages[k, n]
            pairs.append(f'[{n}]({row["archive_url"]}) → ' + jump(row['pdf_page'], row['pdf_page']))
        for i in range(0, len(pairs), 8):
            md += ['　'.join(pairs[i:i+8]), '']
    md += ['所用译本 PDF 的 SHA-256 为 ' + digest.hexdigest() + '。', '']
    with ledger.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)
    report.write_bytes('\n'.join(md).encode('utf-8'))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ['tex', 'pdf', 'index', 'out']:
        cli.add_argument('--' + arg, type=Path, required=True)
    cli.add_argument('--directory', type=Path, default=ROOT/'vh-directory.csv')
    cli.add_argument('--audit-links', action='store_true',
                     help='Check plan rectangles and target text with pypdfium2')
    args = cli.parse_args()
    table = csv_rows(args.directory)
    catalog(args.tex, table)
    loc = positions(args.pdf)
    pages = source_index(args, loc, table)
    count = audit_links(args.pdf, loc, table) if args.audit_links else 0
    write(args, table, pages, loc, count)
    print(len(table), 'items,', len(pages), 'indexed pages,',
          sum(k.startswith('M') for k, _ in pages), 'archive pages,', count, 'links checked')


if __name__ == '__main__':
    main()
