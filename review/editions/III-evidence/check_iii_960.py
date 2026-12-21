"""在 R944 原表上逐次核对 R948、R952、R956、R960，兼容原合订本和分卷本。"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import check_iii as base

require = base.require
MARKS = ((948, '这时已知{[17]}'), (952, '这里先在通常概形'),
         (956, '据第一卷导言第5、6页，正文所引（M）'),
         (960, '逐个共同仿射片看，两种退化均符合作者在'))
TOTAL = {944:4089, 948:4093, 952:4098, 956:4126, 960:4130}
KEY = {'pages':'目标', 'footnotes':'注序', 'equations':'式序', 'references':'目标'}


def book_targets(book, v, stage):
    """hyperref 以真实的 bibitem 键生成 cite. 目标。只把核实过的键交给旧解析器。"""
    bound = '% BEGIN text/ch2.tex' in book
    linked = [m[1] for m in base.LINK.finditer(v) if (m[1] or '').startswith('cite.')]
    expected = ['cite.b17', 'cite.b17', 'cite.b3', 'cite.b5'] if bound and stage >= 948 else []
    require(linked == expected, ('第三卷引用第一卷书目的目标或顺序有变', linked))
    if not expected:
        return book
    clean = base.clean(book)
    items = re.compile(r'\\bibitem(?:\[[^]]+\])?\{(b(?:3|5|17))\}')
    keys = items.findall(clean)
    require(keys == ['b3', 'b5', 'b17'], '第一卷书目键重缺或乱序')
    for key in keys:
        require(r'\hypertarget{cite.'+key+'}' not in clean, '书目目标另有重名 '+key)
        label = r'\hyperlink{cite.'+key+'}{['+key[1:]+']}'
        require(v.count(label) == expected.count('cite.'+key), '书目显示号不符 '+key)
    # 在内存中展开书目命令所生成的隐式定位，不改动第三卷正文。
    return items.sub(lambda m:m[0]+r'\hypertarget{cite.'+m[1]+'}{}', book)


def marker(v, marks):
    flat = base.norm(v)
    hit = [flat.count(text) for _, text in marks]
    require(hit == sorted(hit, reverse=True) and max(hit) <= 1, '阶段标志缺失或重复')
    return marks[sum(hit)-1][0] if any(hit) else 944


def baseline(stage, bound, supplements):
    data = {name:base.table(name) for name in base.SECTIONS}
    index = {name:{r[key]:r for r in data[name]} for name,key in KEY.items()}
    seen = set()
    for filename, stages in supplements:
        if stage < min(stages):
            continue
        changes = base.table(filename)
        require(Counter(int(r['阶段']) for r in changes) == Counter(stages),
                '增补表记录数不符 '+filename)
        for row in changes:
            n = int(row['阶段'])
            if n > stage:
                continue
            table, ident, field = row['表'], row['标识'], row['字段']
            old, new = row['原值'], row['新值']
            k = n, table, ident, field
            require(k not in seen and old != new, ('增补值有误或重复', k))
            seen.add(k)
            if field == '新增':
                require(not old, ('新增行不应有旧值', k))
                entry = json.loads(new)
                if table == 'headings':
                    pos = int(ident)-1
                    require(0 <= pos <= len(data[table]) and entry['标题序']==ident,
                            ('题签插入位置错误', k))
                    data[table].insert(pos, entry)
                    for j,record in enumerate(data[table],1):
                        record['标题序'] = str(j)
                else:
                    require(table == 'references' and entry['目标'] == ident and ident not in index[table],
                            ('引用目标重复或不符', k))
                    index[table][ident] = entry
            else:
                record = index[table][ident]
                require(record[field] == old, ('与前一版不符', k))
                record[field] = new
    refs = index['references']
    data['references'] = [refs[t] for t in sorted(refs) if bound or refs[t]['范围']=='卷内']
    return data


def check(book, strict, sources, marks, totals, supplements, required=None):
    s = base.read(book)
    v = base.split(s)
    stage = marker(v, marks)
    require(required is None or stage == required, ('指定轮次与书稿不符', required, stage))
    if stage == 944:
        return base.verify(book, strict, sources)
    data, bound = base.audit(book_targets(s, v, stage))
    ref = baseline(stage, bound, supplements)
    changed = []
    for name, rows in data.items():
        require(len(rows) == len(ref[name]), name + ' 行数有变')
        for j,(now,old) in enumerate(zip(rows,ref[name]),2):
            for field,value in now.items():
                if old[field] == value:
                    continue
                if field == '源码指纹':
                    changed.append((name,j))
                else:
                    raise ValueError((name,j,field,value,old[field]))
    if changed:
        print('请核对以下表的源码指纹', changed)
        require(not strict, '严格模式下不接受未经核实的变动')
    if sources:
        for row in base.table('sources'):
            h = hashlib.sha256()
            with (sources/row['原件']).open('rb') as f:
                for block in iter(lambda:f.read(1<<20),b''):
                    h.update(block)
            require(h.hexdigest()==row['SHA256'], '原件指纹变化 '+row['原件'])
    links = sum(int(r['次数']) for r in data['references'])
    require(not bound or links == totals[stage], '合订稿引文总数变化')
    print('合订稿' if bound else '第三卷', 'R'+str(stage), '复验通过，254 面，带号式 374，显式链接', links)


SUPPLEMENTS = (('after960', {948:6, 952:19, 956:32, 960:15}),)


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


def main(run):
    cli = argparse.ArgumentParser(description='复核第三卷及其历次增补，须与 check_iii.py 和原表同目录')
    cli.add_argument('book', type=Path)
    cli.add_argument('--strict', action='store_true', help='核对源码指纹')
    cli.add_argument('--sources', type=Path, help='法文原件所在目录')
    cli.add_argument('--revision', type=int, help='要求指定的第三卷核验轮次')
    args = cli.parse_args()
    run(args.book, args.strict, args.sources, args.revision)


if __name__ == '__main__':
    main(verify)
