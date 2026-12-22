"""第四章第四分册。与 R990 的 16 表、check_iv4.py 及逐次增量表同目录使用。

补证按新增顺序逆向校验，恢复原表所用的版本。R1024 已排印合订、分卷可用 --revision 990 检验。
"""
from pathlib import Path
import argparse
import csv
import hashlib
import re
from collections import Counter

import check_iv4 as c

HERE = Path(__file__).resolve().parent
STAGES = ((1146, 'after1146.csv', '49429b896bb14960e929037ea9b63afad193410459ec77d70742c05854e80200'),)
FIELDS = ['阶段', '版本', '对象', '标识', '原值', '新值']
COUNTS = {'合订': [4980, 666, 500, 415], '分卷': [4387, 651, 500, 415]}
BASE = {'合订': '222a4301d8b0e60cc3b771059fc921e9ea74b9821d276c366b16f31d7a13564f',
        '分卷': 'eada547f2695c0fb82e6af6d2544e6fec5ad4e2b062d6add113cfe4cd9f682d2'}
PREFIX = re.compile(r'\\(?:hyperlink\{[^{}]+\}|hyperref\[[^\]]+\])(?=\{)')
require = c.require


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def kind(book):
    require(book.count('% BEGIN section16-body.tex') == book.count('% END B45.tex') == 1,
            '第四分册标志缺失或重复')
    signs = book.count('% BEGIN text/introduction.tex'), book.count(r'\head{分卷说明}')
    require(signs in ((1, 0), (0, 1)), '须输入完整合订或第四卷分卷')
    return '合订' if signs[0] else '分卷'


def tables(stages):
    out = {}
    for n, file, digest in stages:
        path = HERE/file
        require(sha(c.read(path)) == digest, ('增量表指纹', n))
        with path.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.reader(f)
            require(next(reader) == FIELDS, (n, '表头'))
            rows = list(reader)
        require(rows and all(len(r) == len(FIELDS) and r[0] == str(n) for r in rows), (n, '表列'))
        out[n] = rows
    return out


def restore(v, rows):
    # 仅恢复分卷中省掉的链接命令，不改可见文字。偏移量从零计，按第四分册逻辑源码计字符数。
    require(sha(v) == BASE['分卷'] and len(rows) == 608, '分卷原文或跨卷命令数')
    pieces = []
    pos = -1
    count = Counter()
    for n, version, what, key, old, prefix in rows:
        i = int(key)
        require([n, version, what, old] == ['1146', '分卷', '跨卷命令', ''] and
                pos < i < len(v) and v[i] == '{',
                ('分卷偏移', i))
        m = PREFIX.match(prefix + '{')
        require(m and m[0] == prefix, ('还原命令', i))
        count[prefix.split('{')[0].split('[')[0]] += 1
        pieces.extend([v[max(0, pos):i], prefix])
        pos = i
    require(count == {r'\hyperlink': 593, r'\hyperref': 15}, '两种跨卷命令数')
    full = ''.join(pieces) + v[pos:]
    require(sha(full) == BASE['合订'], '分卷未能还原合订原文')
    return full


def cleanlinks(v):
    v = re.sub(r'\\hyperlink\{new:IV-#1:#2\}\{#2\}', r'#2', v)
    v = re.sub(r'\\IV(?:idx|term)ref\{(\d+)\}\{([\d.]+)\}', r'\\hyperlink{new:IV-\1:\2}{\2}', v)
    return re.sub(r'\\ref\{([^{}]+)\}', r'\\hyperref[\1]{}', v)


def refs(v):
    v = cleanlinks(v)
    return [re.findall(pattern, v) for pattern in
            (r'\\hyperlink\{([^{}]+)\}', r'\\hyperref\[([^\]]+)\]',
             r'\\hypertarget\{([^{}]+)\}', r'\\label\{([^{}]+)\}')]


def volume_links(book, v):
    count = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', book))
    label = Counter(re.findall(r'\\label\{([^{}]+)\}', book))
    parts = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', book)
    for scope, part in zip(parts[1::2], parts[2::2]):
        count.update('new:' + scope + ':' + k for k in re.findall(r'\\ega[ps]\{([\d.]+)\}', part))
    outgoing, labels, targets, own = refs(v)
    articles = [a['条目标'] for a in c.register(v)['paragraphs']]
    bad = [(k, count[k]) for k in set(outgoing + targets + articles) if count[k] != 1]
    bad.extend((k, label[k]) for k in set(labels + own) if label[k] != 1)
    require(not bad, ('分卷中目标不唯一或缺失', bad[:10]))


def page(v, offset):
    before = list(re.finditer(r'\\hypertarget\{orig:IV4:(\d+)\}\{\}', v[:offset]))[-1]
    end = v.index(r'\hypertarget{orig:IV4:', offset)
    return before[1], sha(v[before.start():end])


def peel(n, version, v):
    start, stop = f'% begin r{n}\n', f'\n% end r{n}\n\n'
    require(v.count(start) == v.count(stop) == 1, ('补证起讫', n))
    pos = v.index(start)
    end = v.index(stop, pos) + len(stop)
    block = v[pos:end]
    require(block.count('待外审') == 1 and '译者' in block, ('译者署别', n))
    require(not re.search(r'\\(?:hypertarget|label|tag|ega[ps]|transnote|origfootnote|footnote|Corr|Typo)\{',
                          block), ('补证中有未经登记的原文标志', n))
    prev = v[:pos] + v[end:]
    p, before = page(prev, pos)
    q, after = page(v, pos)
    require(p == q, '补证不得挪动原页标')
    article = re.findall(r'\\ega[ps]\{([\d.]+)\}', prev[:pos])[-1]
    rows = []
    def put(what, key, old, new):
        rows.append([str(n), version, what, str(key), str(old), str(new)])
    put('原印页', p, before, after)
    put('所在条', article, pos, end)
    put('译者补证', article, '', sha(block))
    put('全册', 'SHA256', sha(prev), sha(v))
    old = refs(prev)
    new = refs(v)
    for name, a, b in zip(('普通链接', '标签引用', '显式目标', '标签'), old, new, strict=True):
        put('总数', name, len(a), len(b))
    for name, values in zip(('新增链接', '新增标签引用'), refs(block)[:2], strict=True):
        for j, dest in enumerate(values, 1):
            put(name, j, '', dest)
    for j, url in enumerate(re.findall(r'\\href\{([^{}]+)\}', block), 1):
        put('外部引据', j, '', url)
    displays = re.findall(r'(?<!\\)\\\[[\s\S]*?\\\]|\\begin\{(?:equation|align)\*\}[\s\S]*?\\end\{(?:equation|align)\*\}', block)
    put('无号陈列增量', article, 0, len(displays))
    for j, display in enumerate(displays, 1):
        put('新增陈列', j, '', sha(display))
    return prev, rows


def basis(v, sources):
    # 逐项重建 R990 的正文、勘误、目录、索引等 16 表，并逐字段检查。
    old = {Path(name).stem: c.get_table(HERE, name) for name in c.HASHES}
    now = c.rebuild(v)
    for key, rows in now.items():
        require(len(old[key]) == len(rows), (key, '条数'))
        for j, (stored, fresh) in enumerate(zip(old[key], c.portable(rows), strict=True), 1):
            for field, value in fresh.items():
                require(stored[field] == value, (key, j, field, stored[field], value))
    c.check_basis(old, now)
    requested = c.crossrows(old, now)
    b = [a for a in now['paragraphs'] if a['出处'] == '清单三 B53']
    require([a['条号'] for a in b] == list(c.B53) and
            [a['原印页'] for a in b] == ['267'] * 5 and
            [int(a['出处原印页']) for a in b] == [358, 360, 360, 361, 361], '清单 B53 穿插页序')
    print('原表 16 份逐字段相符。页标 360，编号正文 739，式号 334，无号陈列 1017，图 81，箭头 458。')
    print('脚注 31，另有译注 764。目录 81，书目 4，记号 100 引，术语 181 引。')
    print('清单三 A 65 项、B 53 项，关联原页 178 条。B53 在第 267 页的五条依次出自 358、360、360、361、361 页。')
    if sources:
        src, pages = c.scan_inventory(Path(sources), requested)
        for key, actual in [('sources', src), ('scans', pages)]:
            expected = old[key]
            require(len(actual) == len(expected), (key, '原件记录数'))
            for a, b in zip(actual, expected, strict=True):
                require(a == b, ('原件或页对象有变', key, a['原件'], a.get('文件页')))
        print('8 份原件、503 个不同文件页的页树、对象和指纹一致。')
    else:
        print('本次未指定原件目录，未读取原件 PDF。')


def check(path, strict, sources, stages, required):
    # 两版始终逐字验指纹。--strict 与旧接口兼容。
    book = c.read(path)
    version = kind(book)
    active = stages[-1][0] if required is None else required
    require(active == 990 or active in {t[0] for t in stages}, ('未知阶段', active))
    previous = tables(stages)
    v = raw = c.logical_text(c.fascicle(book))
    for n, _, _ in reversed(stages):
        if n > active:
            continue
        v, rows = peel(n, version, v)
        expected = [r for r in previous[n] if r[1] == version and r[2] != '跨卷命令']
        require(rows == expected, (n, version, '补证指纹、增量或位置不符'))
        print('R%d 逐字核验补证及 %d 项增量。' % (n, len(rows)))
    require(sha(v) == BASE[version], (version, '原册指纹有变'))
    require(list(map(len, refs(v))) == COUNTS[version], '原册链接或目标计数')
    restored = restore(v, [r for r in previous[1146] if r[2] == '跨卷命令']) if version == '分卷' else v
    basis(restored, sources)
    if version == '合订':
        c.links(book, v)
        report = c.sourcecheck(book, cleanlinks(raw))
        require(not report['bad'], ('链接目标不唯一或缺失', report['bad'][:10]))
    else:
        volume_links(book, raw)
    links, labels, targets, own = map(len, refs(raw))
    print('R%d %s，普通链接 %d，标签引用 %d，显式目标 %d，标签 %d。链接目标均唯一。'
          % (active, version, links, labels, targets, own))


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, STAGES, required)


def main(verify):
    parser = argparse.ArgumentParser(description='第四章第四分册，合订或第四卷分卷的原表与补证增量')
    parser.add_argument('book', type=Path)
    parser.add_argument('--strict', action='store_true', help='本版始终严格核对指纹')
    parser.add_argument('--sources', type=Path, help='8 份原件所在目录')
    parser.add_argument('--revision', type=int, help='校验指定阶段，990 表示增量之前')
    opt = parser.parse_args()
    verify(opt.book, opt.strict, opt.sources, opt.revision)


if __name__ == '__main__':
    main(verify)
