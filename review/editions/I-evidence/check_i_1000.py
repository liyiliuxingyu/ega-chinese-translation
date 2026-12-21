"""复验第一卷（10.5.5）后的增补。须与 check_i.py 及其原表同目录。"""
import argparse
import hashlib
from pathlib import Path

import check_i as base

require = base.require
KEYS = {'pages': '文件页', 'references': '目标'}


def expected(bound):
    data = {name: base.table(name) for name in base.SECTIONS}
    if not bound:
        data['references'] = [r for r in data['references'] if r['范围'] == '卷内']
    by_id = {name: {r[key]: r for r in data[name]} for name, key in KEYS.items()}
    changes = set()
    for line in base.table('after1000'):
        tag = (line['表'], line['标识'], line['字段'])
        tab, ident, field = tag
        row = by_id[tab][ident]
        require(tag not in changes and row[field] == line['原值'] != line['新值'],
                ('原值不符或重复', tag))
        row[field] = line['新值']
        changes.add(tag)
    require(len(changes) == 27 and {ident for tab, ident, field in changes if tab == 'pages'} == {'186'},
            '增补表的项目数或页号改变')
    return data


def verify(book, strict=False, sources=None):
    s = base.read(book)
    tag = r'译者反例（回答（\hyperlink{para:1:10.5.3}'
    if tag not in s:
        return base.verify(book, strict, sources)
    require(s.count(tag) == 1, '反例题头重复')
    data, bound = base.audit(s)
    old = expected(bound)
    changes = []
    for name, actual in data.items():
        require(len(actual) == len(old[name]), name + ' 行数有变')
        for j, (row, ref) in enumerate(zip(actual, old[name]), 2):
            for field, value in row.items():
                if ref[field] == value:
                    continue
                if field == '源码指纹':
                    changes.append((name, j))
                else:
                    raise ValueError((name, j, field, value, ref[field]))
    if changes:
        print('源码指纹有变化，请核对', changes)
        require(not strict, '严格模式下不接受未经核定的变化')
    if sources:
        for src in base.table('sources'):
            h = hashlib.sha256()
            with (sources/src['原件']).open('rb') as f:
                for block in iter(lambda: f.read(1 << 20), b''):
                    h.update(block)
            require(h.hexdigest() == src['SHA256'], '原件指纹变化 ' + src['原件'])
    links = sum(int(r['次数']) for r in data['references'])
    require(links == (2764 if bound else 2682), '链接总数变化')
    print('合订稿' if bound else '第一卷', 'R1000 复验通过，227 面，反例在原印 187 页，显式链接', links)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description='复验第一卷原稿和 R1000 增补')
    cli.add_argument('book', type=Path)
    cli.add_argument('--strict', action='store_true', help='核对源码指纹')
    cli.add_argument('--sources', type=Path, help='法文底本所在目录')
    args = cli.parse_args()
    verify(args.book, args.strict, args.sources)
