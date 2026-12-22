"""按 R1067 时的五种底本核对复查范围。只用 Python 标准库。

仓库内直接运行本文件。另有逐批底表时使用 --work 指定其上层目录。
--work 与 --emit 新路径同用可重建同一张表，不改现有文件。
"""
import argparse
import csv
import hashlib
import io
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = 'vh-recheck-1067.csv'
HASH = 'd5a9d1ca4a64d4196a1232fd925f232b154d16a516f68cc6c98952f520eb3d83'
FILES = {'F': 'EGA5_francais.pdf', 'E': 'EGAVaiello.pdf', 'P': 'EGAV5.ps',
         'M24': '24.pdf', 'M25': '25.pdf'}
NUMBERS = {'F': [*range(1, 95), 153], 'E': range(1, 62), 'P': range(1, 62),
           'M24': range(1, 76), 'M25': range(1, 97)}
STAGES = [f'R{n}' for n in range(935, 1068, 4)]
SCOPE = {'全页': 'whole', '指定段': 'passage', '相关项': 'item'}
HEADER = ['destination', 'source', 'reader_page', *SCOPE.values(),
          'parallel_folios', 'uncertain_975', 'note']
KEYS = {(src, str(n)): f'leaf:VH:{src}:{n}' for src, numbers in NUMBERS.items()
        for n in numbers}


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as fp:
        return list(csv.DictReader(fp))


def key(row):
    if 'source' in row:
        src = next((k for k in ('F', 'E', 'P') if FILES[k] == row['source']), None)
    else:
        src = 'M' + row['archive']
    return src, row['reader_page']


def put(data, pair, stage, scope):
    require(pair in KEYS and stage in STAGES and scope in SCOPE, (pair, stage, scope))
    require(stage not in data[pair], f'重复记录 {pair} {stage}')
    data[pair][stage] = scope


def archive(work):
    data = defaultdict(dict)
    for stage in STAGES:
        folder = work / ('iii' + stage[1:])
        for name in ('pages.csv', 'montpellier.csv'):
            for row in read(folder / name):
                if row.get('source') == 'EGAIV.3.pdf' and row['scope'] == '相关项':
                    continue
                require(row['note'].strip(), f'{stage} 缺校记')
                put(data, key(row), stage, row['scope'])
    return data


def published(edition, table):
    data = defaultdict(dict)
    # 总进度表逐页归并了各批，段落范围另按快照核定。
    fixed = {}
    for row in table:
        if row['source'] in (FILES['F'], FILES['E'], FILES['P']):
            for scope, field in SCOPE.items():
                for stage in filter(None, row[field].split('+')):
                    marker = key(row), stage
                    require(marker not in fixed, f'范围重出 {marker}')
                    fixed[marker] = scope
    for path in (edition.parent / 'pages.csv', edition / 'montpellier.csv'):
        for row in read(path):
            pair = key(row)
            if pair not in KEYS:
                continue
            for stage in row['evidence'].split('+'):
                if stage not in STAGES:
                    continue
                require(row['note'].strip(), f'{pair} 缺校记')
                scope = row['scope'] if 'archive' in row else fixed.pop((pair, stage), None)
                put(data, pair, stage, scope)
    require(not fixed, f'总表缺少阶段记录 {next(iter(fixed), None)}')
    return data


def crosswalk(edition):
    starts = read(edition / 'vh-starts.csv')
    require(Counter(row['destination'] for row in starts) == Counter(KEYS.values()),
            '页标集合不合')
    links = defaultdict(list)
    notes = {}
    for row in read(edition / 'vh-folios.csv'):
        a, b = row['reader_page'], row['m25_page']
        if row['source'] == '25.pdf':
            require(a == b == '43', '补页位置不合')
            notes['M25', b] = row['qualification']
            continue
        require(row['source'] == FILES['F'] and ('F', a) in KEYS and ('M25', b) in KEYS,
                f'稿页表错位 {a} {b}')
        links['F', a].append('M25:' + b)
        links['M25', b].append('F:' + a)
        notes['F', a] = row['qualification']
    require(all(len(links['F', str(i)]) == 1 for i in NUMBERS['F']), '法稿对应缺漏')
    require(links['M25', '3'] == ['F:1', 'F:153'] and
            links['M25', '70'] == ['F:67', 'F:68'] and
            notes.get(('M25', '43')) and not links['M25', '43'], '重扫或补页错位')
    old = defaultdict(list)
    issues = read(edition / 'vh-uncertain-975.csv')
    require(len(issues) == 17, 'R975 历史疑点条数不合')
    for row in issues:
        a, b = row['reader_page'], row['archive25_page']
        require(row['remaining'] and links['F', a] == ['M25:' + b] and not old['F', a],
                f'旧表疑点错位 F{a}')
        for pair in [('F', a), ('M25', b)]:
            old[pair].append('F:' + a)
    return links, notes, old


def render(data, edition):
    links, notes, old = crosswalk(edition)
    require(set(data) == set(KEYS), '五种底本页次有缺漏')
    require(set().union(*data.values()) == set(STAGES), '批号集合不合')
    count = Counter(scope for group in data.values() for scope in group.values())
    require(count == {'全页': 429, '指定段': 138, '相关项': 104}, count)
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(HEADER)
    for pair, destination in KEYS.items():
        src, page = pair
        columns = ['+'.join(s for s in STAGES if data[pair].get(s) == scope)
                   for scope in SCOPE]
        require(columns[0], f'缺整页记录 {destination}')
        writer.writerow([destination, FILES[src], page, *columns, '+'.join(links[pair]),
                         '+'.join(old[pair]), notes.get(pair, '')])
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path)
    parser.add_argument('--editions', type=Path, default=HERE)
    parser.add_argument('--emit', type=Path)
    args = parser.parse_args()
    if args.emit and not args.work:
        parser.error('--emit 须与 --work 同用')
    path = HERE / TABLE
    data = archive(args.work) if args.work else published(args.editions, read(path))
    result = render(data, args.editions)
    digest = hashlib.sha256(result.encode('utf-8')).hexdigest()
    require(digest == HASH, f'范围或稿页信息与 R1067 不符 {digest}')
    if args.emit:
        with args.emit.open('x', encoding='utf-8', newline='') as out:
            out.write(result)
    else:
        require(path.read_text('utf-8') == result, '复查表与底表、页标或稿页关系不合')
    print('R1067  34 批  388 面  全页 429  指定段 138  相关项 104  旧疑点 17')


if __name__ == '__main__':
    main()
