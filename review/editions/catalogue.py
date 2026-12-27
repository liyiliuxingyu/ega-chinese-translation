"""List review records and export a concordance. Python 3.10+, standard library."""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS = ('勘误 清单一 清单二 清单三 作者订正 作者改文 原引 误引 误植 撤销 疑点 反例 补例 补证 '
         '另证 译者 不成立 待核 待查 待考 待审 待外审 未决 未核 未见外书 缺文 存疑 待复核').split()
SCOPE = {
    256: '可逆层的范数、反映同构与换底条件',
    260: '用范数讨论相对丰沛性与射影性的下降',
    296: '固有性的赋值判据与拟紧性反例',
    300: '赋值环的中心、整闭包和结构层下标',
    552: '（10.8）修正深度的局部可构造性、零茎及非拟紧反例',
}


def records(root: Path):
    found = {}
    for p in root.glob("R[0-9]*.md"):
        m = re.fullmatch(r"R(\d+)\.md", p.name)
        if not m:
            continue
        n = int(m[1])
        if n in found or p.stem != f'R{n:02}':
            raise ValueError(f'Unexpected review identifier: {p.name}')
        lines = p.read_text(encoding='utf-8-sig').splitlines()
        first = next(s.strip() for s in lines if s.strip())
        if not first.startswith('# '):
            raise ValueError(f'No heading in {p.name}')
        title = re.sub(r'^#\s+(?:R\d+\s*)?', '', first).strip()
        if n in SCOPE:
            title += '　' + SCOPE[n]
        found[n] = (p, title, lines)
    if not found or set(found) != set(range(1, max(found)+1)):
        raise ValueError('Review number missing')
    return [found[n] for n in sorted(found)]


def index(items):
    out = [
        '# 逐次校记索引', '',
        '按校记题名列出核对范围，R256、R260、R296、R300 另补具体主题，以便查找历史提交标题未写明的内容。'
        'R552 的提交标题误写“纤维维数”，该次核的是（10.8）的修正深度。'
        '核对范围以各条校记和[逐页表](../pages.csv)为准。版本号不代表整卷验收。', '',
        '[数学疑点与补证跟踪](QUESTIONS.md) · [第 98 版未决表](v98-PENDING_ISSUES.md) · '
        '[第 99 版未决表](v99-PENDING_ISSUES.md) · [最新接续位置](../CHECKPOINT.md)', '',
        '在仓库根目录运行 `python review/editions/catalogue.py --csv findings.csv` 可导出带条号、行号和校记原句的检索表。'
        '同一次校记中可同时出现作者更正、译者意见及未解决问题。关键词只用于查找，不能据此判定问题的状态。', ''
    ]
    for i in range(0, len(items), 50):
        part = items[i:i+50]
        out += ['## ' + part[0][0].stem + ' 至 ' + part[-1][0].stem, '',
                '| 校记 | 范围 |', '| --- | --- |']
        for p, title, _ in part:
            title = re.sub(r'\s+', ' ', title).replace('|', r'\|')
            out.append(f'| [{p.stem}]({p.name}) | {title} |')
        out.append('')
    return '\n'.join(out).encode('utf8')


def concordance(items, path):
    with path.open('x', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['校记', '范围', '校记行号', '命中词', '本行条号及式号', '校记原行', '文件'])
        for p, title, lines in items:
            for number, s in enumerate(lines, 1):
                hits = [word for word in WORDS if word in s]
                if not hits:
                    continue
                refs = list(dict.fromkeys(re.findall(r'(?<![\d.])\d+(?:\.\d+){2,5}(?!\d)', s)))
                row = [p.stem, title, number, '、'.join(hits), '、'.join(refs), s, p.name]
                # Keep formula-like Markdown lines inert in spreadsheet readers.
                writer.writerow([("'" + v if isinstance(v, str) and
                                    v.lstrip().startswith(('=', '+', '-', '@')) else v) for v in row])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Refresh INDEX.md')
    parser.add_argument('--csv', type=Path, help='Export to a new CSV file')
    args = parser.parse_args()
    items = records(HERE)
    from check_ihes import check_notes, inventory
    check_notes(items, inventory())
    md = index(items)
    path = HERE / 'INDEX.md'
    if args.write:
        path.write_bytes(md)
    if path.read_bytes().replace(b'\r\n', b'\n') != md:
        raise SystemExit('INDEX.md is stale. Run catalogue.py --write')
    notes = (HERE/'QUESTIONS.md').read_text(encoding='utf8')
    for item in (md.decode('utf8'), notes):
        for name in re.findall(r'\]\(([^)\s]+)\)', item):
            if not (HERE/name).is_file():
                raise SystemExit(f'Broken link: {name}')
    if args.csv:
        concordance(items, args.csv)
    print(f'{len(items)} review records, two indexes and local links verified')


if __name__ == '__main__':
    main()
