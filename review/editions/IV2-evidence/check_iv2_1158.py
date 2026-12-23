"""第四章第二分册译者补证。与公开 check_iv2.py、原表及历次增量表同目录使用。"""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

import check_iv2 as c

ROOT = Path(__file__).resolve().parent
STAGES = ((1158, 'after1158.csv', '153aa7b55dff7baec2fadebd21176ea69a7c2aebee5a76e06a83345c67c5afe7'),)
FIELDS = ['阶段', '版本', '对象', '标识', '原值', '新值']
FILES = {
    "bibliography.csv": "042c5ad2ca5de488f6d117c9bdc61c2290e20d1c7a436e2cd8d1188391209eb8",
    "contents.csv": "5df09cb610d85cf9c276b542932a5f3496a7d1997d8b041c184b5ffc7b0937b4",
    "diagrams.csv": "a9c96e827e803bd72ba9b606be77002dac24519a45d9912753089621a0ad331b",
    "equations.csv": "49ec465ed1305e910961fceee3c0f6122ee9380617d15558074f7d4a317b222d",
    "errata.csv": "b0cb9b23bf5d339e50149725638b3ee2bb1e06a6d6cd55be9ad69164355ad4d3",
    "footnotes.csv": "0326b6db45a58c37ea3786f568d836116b271f5a253b98757450cc8be4151805",
    "headings.csv": "3037dbf0a6f480a82c1d4a945c6a1e2a59141bda0ed3c082a05fbe2d174f72a9",
    "indices.csv": "b00c2f22e12fc4e8397eb09b38a6df782961f2186c4762e093fa372b7517696a",
    "items.csv": "72fdc92b1bb830a998e87d76aa96a988d474534c568c29daa2496fc8936eb9db",
    "pages.csv": "be0e2a45db44b699aeac9c547336d98d42c17dbed07946b2ec2c8035775389ec",
    "questions.csv": "8b2dc88056e0220351197900cc36845ce308b8d0b63af9df0b545a8cb84c04cf",
    "references.csv": "aef69b0505c56682f61fa9b40f16a69bf57498e799c82db3b22a0728368ad080",
    "sources.csv": "e1ebc8bc200ad2e64f81c3f61f9053a1033ad35303c328aa849d74f287b367c9"
}
BASE = {'合订': 'e2aabb53a13caa2636d1cae201421411cc2adf4cb126a966de4e0f56be24e2a8',
        '分卷': 'c6b77d680f9021944d3e509e0fae7bd1ec89f43d26d577b32c44af9bedef193b'}
require = c.require


def sha(s):
    return hashlib.sha256(s.encode('utf8')).hexdigest()


def text(book):
    start, end = '% BEGIN fascicle2-cover.tex', '% END section7-body.tex'
    require(book.count(start) == book.count(end) == 1, '第二分册起讫标记不唯一')
    v = book[book.index(start):book.index(end)]
    # 与 check_iv2.audit 同样，只在整段原句完全匹配时还原排印稿合排的三个箭头。
    original = r'蕴含关系 d) $\Rightarrow$ a) $\Rightarrow$ b) $\Rightarrow$ c) 都是直接的。对最后一步，须用（4.6.10）'
    printed = r'蕴含关系 $\,\mathrm{d)}\Rightarrow\mathrm{a)}\Rightarrow\mathrm{b)}\Rightarrow\mathrm{c)}$ 都是直接的。对最后一步，须用（4.6.10）'
    require(v.count(original) + v.count(printed) == 1, '（4.6.10）引句重出或有变')
    return v.replace(printed, original)


def version(book):
    signs = book.count('% BEGIN text/ch2.tex'), book.count(r'\head{分卷说明}')
    require(signs in ((1, 0), (0, 1)), '须输入合订稿或第四卷分卷')
    return '合订' if signs[0] else '分卷'


def counts(data):
    return sum(int(a['次数']) for a in data['references'])


def load(stages):
    for name, digest in FILES.items():
        require(sha(c.read(ROOT/name)) == digest, ('公开原表有变', name))
    out = {}
    for n, name, digest in stages:
        require(sha(c.read(ROOT/name)) == digest, ('增量表指纹', n))
        with (ROOT/name).open(encoding='utf-8-sig', newline='') as f:
            reader = csv.reader(f)
            require(next(reader) == FIELDS, (n, '表头'))
            rows = list(reader)
        require(rows and all(len(row) == len(FIELDS) and row[0] == str(n) for row in rows), (n, '表列'))
        out[n] = rows
    return out


def compact(record):
    return json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def peel(n, book):
    v, ver = text(book), version(book)
    start, stop = f'% begin r{n}\n', f'\n% end r{n}\n\n'
    require(v.count(start) == v.count(stop) == 1, ('译者补证起讫', n))
    a = v.index(start)
    b = v.index(stop, a) + len(stop)
    block = v[a:b]
    require(block.count('待外审') == 1 and '译者' in block, (n, '译者署别'))
    require(not re.search(r'\\(?:hypertarget|label|tag|ega[ps]|transnote|origfootnote|footnote|cmt)\{', block),
            (n, '补证中有未经登记的正文标识'))
    require(book.count(block) == 1, (n, '重出'))
    old = book.replace(block, '')
    require(text(old) == v[:a] + v[b:], (n, '还原位置'))
    printed = list(c.PAGE.finditer(v[:a]))[-1][1]
    article = list(c.ITEM.finditer(v[:a]))[-1][1]
    rows = []
    def put(kind, key, orig, new):
        rows.append([str(n), ver, kind, str(key), str(orig), str(new)])
    put('本册', 'SHA256', sha(text(old)), sha(v))
    put('译者补证', article, '', sha(block))
    put('原页位置', printed, a, b)
    for i, url in enumerate(re.findall(r'\\href\{([^{}]+)\}', block), 1):
        put('外部引据', i, '', url)
    for i, m in enumerate(c.LINK.finditer(block), 1):
        put('新增引用', i, '', m[1] or m[2])
    for i, m in enumerate(c.DISP.finditer(block), 1):
        put('新增无号陈列', i, '', sha(m[0]))
    return old, rows


def difference(n, ver, prev, current, rows):
    def put(kind, key, orig, new):
        rows.append([str(n), ver, kind, str(key), str(orig), str(new)])
    put('总数', '链接', counts(prev), counts(current))
    put('总数', '脚注外标识', len(prev['headings']), len(current['headings']))
    for key in c.TABLES:
        a, b = prev[key], current[key]
        if a == b:
            continue
        require(key in ['pages', 'references', 'headings'], ('原文记录变化', key))
        if key == 'headings':
            def strip(seq):
                return [{k: v for k, v in row.items() if k != '标识序'} for row in seq]
            added = [r for r in b if strip([r])[0] not in strip(a)]
            require(added and strip(a) == strip([r for r in b if r not in added]), '旧标识的顺序或内容有变')
            for r in added:
                put(key, r['标识序'], '', compact(r))
            continue
        def bytarget(seq):
            index = {r['目标']: r for r in seq}
            require(len(index) == len(seq), ('目标重复', key))
            return index
        left, right = bytarget(a), bytarget(b)
        require(left.keys() <= right.keys(), ('漏项', key))
        for dest, record in right.items():
            before = left.get(dest, {})
            for name, value in record.items():
                if before.get(name) != value:
                    put(key, dest + '/' + name, before.get(name, ''), value)
    return rows


def basis(data, bound, sources):
    for name, rows in data.items():
        old = c.rows(name)
        if name == 'references' and not bound:
            old = [r for r in old if r['范围'] != '跨卷']
        require(len(rows) == len(old), ('原表行数有变', name))
        for i, (now, record) in enumerate(zip(rows, old, strict=True), 2):
            for f, value in now.items():
                require(record.get(f) == value, (name, i, f, record.get(f), value))
    require(counts(data) == (4156 if bound else 3536), '原表链接数')
    require(next(r for r in data['errata'] if r['目标'] == 'err3a:iv2:7.5.4') ==
            dict(第四分册原印起页='346', 部分='A', 目标='err3a:iv2:7.5.4', 第二分册引用原页='206'),
            '（7.5.4，iii）勘误对应原页')
    print('原有 13 表指纹相符。第二分册 228 面、569 条、带号式 145、图 25、箭头 134、注 543、初刊原注 6。')
    print('清单三 A 部 20 处、B 部 11 处，书目 6，索引 131，目录 68。（7.5.4，iii）原印第 206 页对第四分册第 346 页。')
    if sources:
        for src in c.rows('sources'):
            h = hashlib.sha256()
            with (Path(sources)/src['原件']).open('rb') as f:
                for block in iter(lambda: f.read(1 << 20), b''):
                    h.update(block)
            require(h.hexdigest() == src['SHA256'], ('原件指纹有变', src['原件']))
        print('3 份法文原件的整件指纹相符。')
    else:
        print('本次未指定原件目录，未读取原件 PDF。')


def check(path, strict, sources, stages, required):
    # --strict 与既有核验脚本兼容。本版始终严格核验全部字段及指纹。
    book = c.read(path)
    ver = version(book)
    active = stages[-1][0] if required is None else required
    require(active == 984 or active in {t[0] for t in stages}, ('未知阶段', active))
    expected = load(stages)
    data, bound = c.audit(book)
    require(bound == (ver == '合订'), '版本标识不符')
    current_total = counts(data)
    for n, _, _ in reversed(stages):
        if n > active:
            continue
        book, changed = peel(n, book)
        registered = [r for r in expected[n] if r[1] == ver]
        require(registered[:len(changed)] == changed, ('补证增量或位置有变', n, ver))
        base, was_bound = c.audit(book)
        require(was_bound == bound, '分卷标识有变')
        changes = difference(n, ver, base, data, changed)
        require(changes == registered, ('逐字段增量不符', n, ver))
        print('R%d 逐项核对 %d 项增量。' % (n, len(changes)))
        data = base
    require(sha(text(book)) == BASE[ver], ('第二分册原文指纹', ver))
    basis(data, bound, sources)
    print('R%d %s，链接 %d 处，编号、显示文字及目标唯一性复核通过。' % (active, ver, current_total))


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, STAGES, required)


def main(verify):
    parser = argparse.ArgumentParser(description='第四章第二分册，复核合订或第四卷分卷')
    parser.add_argument('book', type=Path)
    parser.add_argument('--strict', action='store_true', help='始终严格核对指纹')
    parser.add_argument('--sources', type=Path, help='含 sources.csv 所列原件的目录')
    parser.add_argument('--revision', type=int, help='指定阶段，984 表示补证前')
    opt = parser.parse_args()
    verify(opt.book, opt.strict, opt.sources, opt.revision)


if __name__ == '__main__':
    main(verify)
