"""Rebuild the V-H source index from the project ledgers, TeX and PDF.
Python 3.10+, plus Poppler pdfinfo when --pdf is supplied.
"""
import argparse
import csv
import hashlib
import os
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
NAMES = {'F': 'EGA5_francais.pdf', 'E': 'EGAVaiello.pdf', 'P': 'EGAV5.ps',
         'M24': '24.pdf', 'M25': '25.pdf'}
RANGES = {'F': [*range(1, 95), 153], 'E': range(1, 62), 'P': range(1, 62),
          'M24': range(1, 76), 'M25': range(1, 97)}
TAG = re.compile(r'\\hypertarget\{(leaf:VH:(?:F|E|P|M24|M25):[0-9]+)\}\{\}')
DEST = re.compile(r'^\s*(\d+)\s+\[\s*XYZ\s+([.\d-]+)\s+([.\d-]+)\s+[^\]]*\]\s+"(leaf:VH:[^"]+)"', re.M)
NOTES = {
    'F1': '与 F153 对勘，拟目、说明（英本作提要）分排。',
    'F2': '接说明（英本作提要），F153 异扫另列。',
    'F20': '划去的（4.6）和栏外残字另注。',
    'F23': '右上与页脚号码分属不同序列。',
    'F27': '参见阶段记录中关于换入末段的说明。',
    'F30': '旧（8.2）划销稿中断。',
    'F40': '与 F41 间须读 M25 第 43 页。',
    'F41': '从 M25 第 43 页末的（8.8）起句接读。',
    'F55': '（9.4）、（9.5）原稿未写足，译者讨论另列。',
    'F67': '与 F68 为同一纸页，正文共用。',
    'F68': 'F67 的另一扫描，不重复计入原文。',
    'F80': '（13.4）原分项次序见校注。',
    'F81': 'd 写在 c 之前，依校注辨次序。',
    'F82': '馆藏右上另有 bis 标识。',
    'F90': '右上 85，页脚 90。',
    'F92': '页脚未见完整号码，藏稿右上 87。',
    'F93': '微分条件涉及的图号据藏稿核定。',
    'F94': '止于信末，F95 另篇。',
    'F153': 'F1 异扫，页标接入校记。',
    'M25:43': '补 F40 和 F41 之间的缺叶。',
    'M25:70': '对应 F67 及 F68 两次扫描。',
    'M24:49': '由（8.7，c）切映射直接跳接到（8.8）中像的闭包。',
    'M24:75': '本篇在此稿止于第 11 目。',
}


def stop(message):
    raise SystemExit(message)


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)


def find_pages(path):
    run = subprocess.run(['pdfinfo', '-dests', str(path.resolve())], check=True,
                         stdout=subprocess.PIPE)
    result = {}
    for page, x, y, dest in DEST.findall(run.stdout.decode('utf-8', 'replace')):
        if dest in result:
            stop(f'Duplicate PDF destination {dest}')
        result[dest] = (int(page), x, y)
    if not result:
        stop('No V-H destinations in the PDF. Use the whole volume or a chapter proof.')
    return result


def normalize(text):
    # Pin the first phrase after an anchor. Collapse layout without modifying TeX on disk.
    text = re.sub(r'(?<!\\)%[^\n]*\n?', '', text)
    text = re.sub(r'\\hypertarget\{[^{}]+\}\{\}', '', text)
    text = re.sub(r'\\(?:hyperlink|hyperref|href)\{[^{}]*\}\{([^{}]*)\}', r'\1', text)
    text = re.sub(r'\\(?:nobreak|noindent|medskip|smallskip|enspace|qquad|quad|par)\b', '', text)
    text = re.sub(r'\\(?:textbf|emph)\{([^{}]*)\}', r'\1', text)
    text = text.replace(r'\textsuperscript{,\,}', '').replace(r'\textsuperscript{,}', '')
    return re.sub(r'\s+', ' ', text).strip()


def load_starts(path, expected, strict):
    starts = {}
    if path.is_file():
        for row in read_csv(path):
            dest = row.get('destination', '')
            if dest not in expected or dest in starts:
                stop(f'Unexpected or duplicate page start {dest!r}')
            if None in row or any(not (row.get(key) or '').strip() for key in
                                  ('boundary', 'offset', 'needle', 'description')):
                stop(f'Incomplete page start {dest}')
            pos = row['offset']
            if not re.fullmatch(r'[0-9]{1,3}', pos) or int(pos) + len(row['needle']) > 132:
                stop(f'Invalid page-start offset {dest}')
            starts[dest] = row
    if strict and set(starts) != expected:
        stop('Missing page starts ' + str(sorted(expected - set(starts))))
    return starts


def revised_starts(tex, starts):
    """按译稿中实际收入的修订取页首。旧稿仍严格使用原表。"""
    text = tex.read_text(encoding='utf-8-sig')
    revised = starts.copy()
    seen = set()
    for row in read_csv(HERE / 'vh-starts-1568.csv'):
        if None in row or not all(row.values()):
            stop('Incomplete V-H page-start revision')
        tag = 'ihes-' + row['section'] + ' ' + row['revision']
        left, right = '% begin ' + tag, '% end ' + tag
        begin, end = text.find(left + '\n'), text.find(right + '\n')
        active = begin >= 0 or end >= 0
        if active and not (0 <= begin < end and
                           text.count(left + '\n') == text.count(right + '\n') == 1):
            stop(f'Invalid V-H revision boundary: {tag}')
        for key in ('first', 'second'):
            dest = 'leaf:VH:' + row[key]
            old = starts.get(dest)
            if (dest in seen or not old or old['offset'] != '0' or
                    old['needle'] != row['before'] or len(row['after']) > 132):
                stop(f'Invalid V-H page-start revision: {dest}')
            seen.add(dest)
            if active:
                anchor = r'\hypertarget{' + dest + '}{}'
                if text.find(anchor, begin, end) < 0:
                    stop(f'{dest} outside revision {tag}')
                revised[dest] = dict(old, needle=row['after'], description=row['description'])
    if len(seen) != 10:
        stop('Missing R1568 page-start records')
    return revised


def find_tex(path):
    src = path.read_text(encoding='utf-8-sig')
    left = src.find(r'\renewcommand{\newscope}{V-H}')
    if left < 0:
        stop('Missing V-H scope in TeX.')
    right = src.find(r'\renewcommand{\newscope}{V-L}', left + 1)
    body = src[left:right if right >= 0 else len(src)]
    result = {}
    context = {}
    part = ''
    cursor = 0
    for number, line in enumerate(body.splitlines(keepends=True), 1):
        if line.startswith('% BEGIN '):
            part = line[8:].strip()
        code = re.split(r'(?<!\\)%', line, maxsplit=1)[0]
        for match in TAG.finditer(code):
            dest = match[1]
            if dest in result:
                stop(f'Duplicate TeX destination {dest}')
            result[dest] = (part, number, match.start() + 1)
            pos = cursor + match.end()
            context[dest] = normalize(body[pos:pos + 500])[:132]
        cursor += len(line)
    if not result:
        stop('No V-H labels in TeX.')
    return result, context


def load_ledgers(pages, mont):
    rows = defaultdict(list)
    inverse = {v:k for k,v in NAMES.items() if not k.startswith('M')}
    for r in read_csv(pages):
        k = inverse.get(r['source'])
        if not k or int(r['reader_page']) not in RANGES[k]:
            continue
        rows[k, int(r['reader_page'])].append(r)
    for r in read_csv(mont):
        k = 'M' + r['archive']
        if k not in RANGES or int(r['reader_page']) not in RANGES[k]:
            continue
        rows[k, int(r['reader_page'])].append(r)
    return rows


def load_folios(path, strict):
    folios = {}
    partners = defaultdict(list)
    if path.is_file():
        for row in read_csv(path):
            key = {'EGA5_francais.pdf': 'F', '25.pdf': 'M25'}.get(row['source'])
            n, m = int(row['reader_page']), int(row['m25_page'])
            if key == 'F' and n in RANGES['F']:
                # F153 is an alternate scan of F1. M25:43 fills a gap. F67/F68 are repeats.
                other = 3 if n == 153 else n + (3 if 41 <= n <= 67 else 2)
            elif key == 'M25' and n == 43:
                other = 43
            else:
                stop(f'Unexpected folio {row["source"]} {n}')
            if m != other or (key, n) in folios:
                stop(f'Wrong or duplicate folio {key} {n}')
            folios[key, n] = row
            partners[m].append(f'{key}:{n}')
    if strict and len(folios) != len(RANGES['F']) + 1:
        stop('Missing F foliations or M25:43 supplement')
    for n, keys in partners.items():
        if ('M25', n) not in folios:
            folios['M25', n] = folios['F', int(keys[0].split(':')[1])]
    return folios, partners


def index(args):
    source, context = find_tex(args.tex)
    expected = {f'leaf:VH:{key}:{n}' for key, ns in RANGES.items() for n in ns}
    starts = load_starts(args.starts, expected, args.strict)
    if args.starts.resolve() == (HERE / 'vh-starts.csv').resolve():
        starts = revised_starts(args.tex, starts)
    proof = find_pages(args.pdf) if args.pdf else {}
    if args.pdf and set(source) != set(proof):
        stop('TeX/PDF destinations differ ' + str(sorted(set(source) ^ set(proof))))
    ledger = load_ledgers(args.pages, args.mont)
    folios, partners = load_folios(args.folios, args.strict)
    output = []
    for key, region in RANGES.items():
        for n in region:
            dest = f'leaf:VH:{key}:{n}'
            part, line, column = source.get(dest, ('', '', ''))
            page, x, y = proof.get(dest, ('', '', ''))
            start = starts.get(dest, {})
            checked = bool(start and context.get(dest, '').startswith(start['needle'], int(start['offset'])))
            if args.strict and not checked:
                stop(f'Page start mismatch {dest} at V-H line {line or "?"}')
            start_check = ('相符' if checked else '缺页标' if not line else
                           '待核' if not start else '不符')
            at = ledger[key, n]
            def join(field):
                return ' ｜ '.join(dict.fromkeys(r[field] for r in at if r.get(field)))
            label = f'{key}:{n}' if key.startswith('M') else f'{key}{n}'
            marks = folios.get((key, n), {})
            pair = ''
            if marks:
                m = int(marks['m25_page'])
                pair = ' ｜ '.join(a for a in [*partners[m], f'M25:{m}']
                                   if a != f'{key}:{n}')
            if args.strict and key == 'F' and not marks:
                stop('Missing folio ' + dest)
            if args.strict and (not line or not at or not join('evidence')):
                stop('Missing destination or evidence ' + dest)
            url = ('https://grothendieck.umontpellier.fr/' + NAMES[key] + '#page=' + str(n)
                   if key.startswith('M') and join('evidence') else '')
            output.append(dict(source=NAMES[key], reader_page=n, source_key=key,
                               printed_page=join('archive_leaf') or join('printed_page'),
                               footmark=marks.get('footmark', '') if key == 'F' else '',
                               m25_page=marks.get('m25_page', ''),
                               m25_left=marks.get('m25_left', ''), m25_upper=marks.get('m25_upper', ''),
                               parallel_scan=pair, legacy_page=join('legacy_page'),
                               folio_note=marks.get('qualification', ''),
                               translation=join('translation'),
                               review=join('review'), math=join('math'), scope=join('scope'),
                               reliability=join('reliability'), evidence=join('evidence'), note=join('note'),
                               target=dest, part=part, chapter_line=line, chapter_column=column,
                               pdf_page=page, pdf_x=x, pdf_y=y, archive_url=url,
                               qualification=NOTES.get(label, ''),
                               start_type=start.get('boundary', ''), start_offset=start.get('offset', ''),
                               start_needle=start.get('needle', ''), start_note=start.get('description', ''),
                               start_check=start_check,
                               status='页首不符' if start_check == '不符' else
                                      '已定位' if line and at and join('evidence') else
                                      '缺逐页依据' if line else '缺页标' if join('evidence') else '待核'))
    if set(source) - expected:
        stop('Unexpected V-H destinations ' + str(sorted(set(source) - expected)))
    args.out.mkdir(parents=True, exist_ok=True)
    index_csv = args.out/'vh-index.csv'
    links = args.out/'vh-links.md'
    if {p.resolve() for p in [index_csv, links]} & {p.resolve() for p in
              [args.pages, args.mont, args.folios, args.starts, args.tex, args.pdf] if p}:
        stop('An output would replace an input file.')
    with index_csv.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=output[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(output)
    content = ['# 超平面截面与锥投影　原件页次索引', '',
               '各栏按文件阅读器页次排列，馆藏题页计作第一页。链接只列有页标且有依据的页次。',
               '页标说明在译文中的位置。页界、合排与移录、译校范围、数学复核情况和缺文见[逐页台账](vh-index.csv)。', '',
               '旧法稿第 40 页后接藏稿 25 第 43 页，再续旧法稿第 41 页。第 67、68 页为重扫，第 153 页是第 1 页异扫。', '']
    if args.pdf:
        rel = quote(Path(os.path.relpath(args.pdf, args.out)).as_posix(), safe='/._-')
        content += ['[打开译本](' + rel + ')。数字跳至该版 PDF 的实际文件页。', '',
                    'PDF SHA-256 为 ' + hashlib.sha256(args.pdf.read_bytes()).hexdigest() + '。', '']
    else:
        content += ['此清单未附校样。用 --pdf 指定与源码对应的 PDF 可生成跳转链接。', '']
    matched = sum(r['start_check'] == '相符' for r in output)
    content += [f'页标后译文的定位短语相符 {matched} 项，共 {len(output)} 项。'
                '此项只核对短语的位置。', '']
    for key, name in NAMES.items():
        rr = [r for r in output if r['source_key'] == key]
        content += [f'## {key}　{name}', '']
        links_for_source = []
        for r in rr:
            title = str(r['reader_page'])
            if r['status'] == '已定位':
                links_for_source.append(f'[{title}]({rel}#page={r["pdf_page"]})'
                                        if args.pdf else title)
        for i in range(0, len(links_for_source), 15):
            content += ['　'.join(links_for_source[i:i+15]), '']
        need = [str(r['reader_page']) for r in rr if r['status'] != '已定位']
        if need:
            content += ['尚待核定的页次为 ' + '、'.join(need) + '。', '']
        if key.startswith('M') and links_for_source:
            content += ['[馆藏原件](https://grothendieck.umontpellier.fr/' + name + ')', '']
    links.write_bytes(('\n'.join(content).rstrip() + '\n').encode('utf-8'))
    print(len(output), 'entries', dict(Counter(r['status'] for r in output)),
          'starts', dict(Counter(r['start_check'] for r in output)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--tex', type=Path, required=True, help='V-H, volume V or collection TeX')
    p.add_argument('--pdf', type=Path, help='PDF compiled from that source')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--folios', type=Path, default=HERE/'vh-folios.csv')
    p.add_argument('--starts', type=Path, default=HERE/'vh-starts.csv')
    p.add_argument('--pages', type=Path, default=HERE.parent/'pages.csv')
    p.add_argument('--mont', type=Path, default=HERE/'montpellier.csv')
    p.add_argument('--strict', action='store_true', help='Require all 388 destinations, ledger records and matching page starts')
    index(p.parse_args())


if __name__ == '__main__':
    main()
