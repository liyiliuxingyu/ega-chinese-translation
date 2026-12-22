"""用 Python 标准库检查第五章 R1068 非超平面稿的页键、定位、异文与待核表。"""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import csv
import hashlib
import io
import json
import re

HERE = Path(__file__).resolve().parent
FILES = {
    'F': ('EGA5_francais.pdf', 95, 171),
    'M': ('25.pdf', 97, 185),
    'E': ('EGAVaiello.pdf', 62, 112),
    'S': ('EGAV1-2.ps', 1, 6),
    'P': ('EGAV6.ps', 1, 24),
}
BLANK = {'M97', 'M98', 'M140', 'M158', 'M166', 'M174'}
SUPP = {'F148', 'F149', 'E112', 'M135', 'M136'}
EXTRA = {'F126': 'vl:del:126', 'F136': 'vl:del:136', 'F140': 'vl:old:140',
         'M171': 'leaf:VS:M25:171end'}


def require(test, info):
    if not test:
        raise SystemExit('核验未通过 ' + str(info))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def filehash(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for buf in iter(lambda: f.read(1024 * 1024), b''):
            h.update(buf)
    return h.hexdigest()


def read_csv(path, expected):
    data = path.read_bytes().replace(b'\r\n', b'\n')
    require(sha(data) == expected, path.name + ' SHA-256')
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))


def check_rows(base, info, old):
    rows = read_csv(base / info['page_table'], info['table_sha256'])
    wanted = {a + str(i) for a, (_, lo, hi) in FILES.items() for i in range(lo, hi + 1)}
    index = {r['页键']: r for r in rows}
    require(len(rows) == 247 and set(index) == wanted, '页键集合')
    groups, pairs, anchors = {}, {}, set()
    for k, row in index.items():
        require(all(isinstance(v, str) and not v.lstrip().startswith(('=', '+', '-', '@'))
                    for v in row.values()), k + ' 列数或特殊字符')
        require(row['来源'] == FILES[k[0]][0] and row['文件页'] == k[1:], k + ' 文件页')
        g, h = row['记录组'], row['同叶异扫']
        require(g in index and row['主题'] and row['旧核对批次'], k + ' 主题与依据')
        if k in BLANK:
            require(row['主状态'] == '空白面' and g == k and not h, k)
            require(not any(row[a] for a in ('页标', '另见页标', '节选行', '旧疑今释', '异文', '待核')), k)
            continue
        a = row['页标']
        require(a and a not in anchors and int(row['节选行']) > 0, k + ' 定位')
        anchors.add(a)
        require(row['另见页标'] == EXTRA.get(g, ''), k + ' 补录')
        status = next((a for a in ('待核', '异文', '旧疑今释') if row[a]), '')
        require(status and row['主状态'] == status, k + ' 核对状态')
        if k == 'F153':
            require(h == 'F1' and g == k and a == 'vl:coll:153', k)
        elif h:
            require(h in index and index[h]['同叶异扫'] == k and {h[0], k[0]} == {'M', 'F'}, k)
            require(g == (k if k[0] == 'F' else h), k + ' 记录组')
            if k[0] == 'F':
                pairs[k] = h
            for col in ('节选行', '另见页标', '主题', '主状态', '旧疑今释', '异文', '待核'):
                require(row[col] == index[h][col], k + ' ' + col)
        else:
            require(g == k and k[0] != 'F', k + ' 单页')
        groups[g] = index[g]
    require(len(pairs) == info['paired'] == 76 and len(set(pairs.values())) == 76, '76 对双扫')
    require(len(anchors) == info['anchors'] == 241 and len(groups) == 165, '241 定位与 165 记录组')
    require(set(info['blank']) == BLANK and info['legacy_anchors'] == 236, '空白面与旧表')
    require(set(info['in_text_but_unindexed_822']) == {'F148', 'F149', 'E112'}
            and set(info['anchors_added_1036']) == {'M135', 'M136'}, '书信五个页标')
    require(sum(bool(v['续核范围']) for v in rows) == info['续核范围有登记'], '续核范围')
    def stats(part):
        return {'合计': len(part),
                '互斥主状态': {a: sum(row['主状态'] == a for row in part)
                               for a in ('旧疑今释', '异文', '待核', '空白面')},
                '可并存字段': {a: sum(bool(row[a]) for row in part) for a in ('旧疑今释', '异文', '待核')}}
    require(info['file_pages'] == stats(rows) and info['text_groups'] == stats(groups.values()), '分类计数')
    for prefix in FILES:
        require(info['page_counts'][prefix] == stats([r for k, r in index.items() if k[0] == prefix]), prefix)
    if old:
        prior = read_csv(old, info['baseline_sha256'])
        require(len(prior) == 247, 'R822 行数')
        names = {v[0]: k for k, v in FILES.items()}
        for r in prior:
            k = names[r['source']] + r['reader_page']
            row = index[k]
            require(r['scope'] == row['R822范围'], k + ' R822 范围')
            if k in SUPP:
                require(not r['target'] and row['页标'] and 'R1036' in row['续核范围'], k)
            else:
                require(r['target'] == row['页标'], k + ' 旧页标')
                require(r['source_sha256'] == info['source_sha256'][r['source']], k + ' 旧底本')
                if r['parallel_file_page']:
                    require(r['parallel_file_page'] == row['同叶异扫'][1:], k + ' 同叶')
        print('R822 旧页标 236，旧文三处与补记两处均已定位。')
    print('文件页 247，空白面 6，页标 241，双扫 76 对，记录组 165。')
    print('待核 %d 面，归入 %d 组。' % (info['file_pages']['可并存字段']['待核'],
                                       info['text_groups']['可并存字段']['待核']))
    return index, pairs


def check_tex(book, index, pairs, info):
    start = book.index(r'\renewcommand{\newscope}{V-S}')
    sep = book.index(r'\renewcommand{\newscope}{V-H}', start)
    second = book.index(r'\renewcommand{\newscope}{V-L}', sep)
    endmark = '% END continuations/v28_deleted_addenda.tex'
    stop = book.index(endmark, second)
    t = book[start:sep] + book[second:stop] + endmark + '\n'
    require(sha(t.encode()) == info['section_sha256_utf8_lf']
            and t.count('\n') == info['section_lines'], '非 H 截面。请用 R1068 定稿')
    def marker(a):
        return r'\hypertarget{' + a + '}{}'
    for k, r in index.items():
        if k in BLANK:
            continue
        tag = marker(r['页标'])
        require(t.count(tag) == 1 and 1 + t.count('\n', 0, t.index(tag)) == int(r['节选行']), k)
        if k in pairs:
            require(tag + marker(index[pairs[k]]['页标']) in t, k + ' 配对标')
        if r['另见页标']:
            require(t.count(marker(r['另见页标'])) == 1, k + ' 补录')
    dest = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', book))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', book))
    piece = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', book)
    for scope, data in zip(piece[1::2], piece[2::2]):
        dest.update('new:' + scope + ':' + n for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', data))
    for n, a, b in ((2, 'text/ch2.tex', 'text/ch3_01_05.tex'),
                    (3, 'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')):
        part = book[book.index('% BEGIN ' + a):book.index('% BEGIN ' + b)]
        dest.update('para:' + str(n) + ':' + k
                    for k in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', part))
    dest.update('errIII:' + k for k in re.findall(r'\\errIII\{(\d+)\}', book))
    checks = {'links': re.findall(r'\\hyperlink\{([^{}]+)\}', t),
              'refs': re.findall(r'\\hyperref\[([^\]]+)\]', t),
              'targets': re.findall(r'\\hypertarget\{([^{}]+)\}', t),
              'labels': re.findall(r'\\label\{([^{}]+)\}', t)}
    bad = [k for k in checks['links'] + checks['targets'] if dest[k] != 1]
    bad += [k for k in checks['refs'] + checks['labels'] if labels[k] != 1]
    require(not bad, bad)
    checks['bad'] = bad
    require({k: len(v) for k, v in checks.items()} == info['cross_references'], '互引数')
    for env in ('tikzcd', 'tikzpicture'):
        require(t.count(r'\begin{' + env + '}') == t.count(r'\end{' + env + '}') == info[env], env)
    print('R1068 节选指纹及定位通过，424 处链接与 56 处标签互引均唯一。')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--dir', type=Path, default=HERE, help='表与 JSON 的目录')
    parser.add_argument('--baseline', type=Path, help='历史 nonh-coverage-822.csv 路径，默认查同目录')
    parser.add_argument('--tex', type=Path, help='R1068 合并的完整 TeX 源码')
    parser.add_argument('--sources', type=Path, help='四份归档底本所在目录')
    parser.add_argument('--montpellier', type=Path, help='第 25 号馆稿路径，可单独核验')
    args = parser.parse_args()
    info = json.loads((args.dir / 'nonh-gaps-1068.json').read_text(encoding='utf-8-sig'))
    prior = args.dir / 'nonh-coverage-822.csv'
    index, pairs = check_rows(args.dir, info, args.baseline or (prior if prior.exists() else None))
    if args.tex:
        check_tex(args.tex.read_text(encoding='utf-8-sig'), index, pairs, info)
    for prefix, (name, _, _) in FILES.items():
        src = args.montpellier if prefix == 'M' else (args.sources / name if args.sources else None)
        if src is not None:
            require(filehash(src) == info['source_sha256'][name], name + ' SHA-256')
            print(name, 'SHA-256 通过。')


if __name__ == '__main__':
    main()
