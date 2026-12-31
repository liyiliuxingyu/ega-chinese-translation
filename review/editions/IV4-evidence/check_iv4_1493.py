"""复验第四章第四分册的术语、算例和历次补证。同目录须有此前程序与原表。"""
import csv
import io
import json
import re
import tempfile
from pathlib import Path

import check_iv4 as c
import check_iv4_1146 as base
import check_iv4_1210 as first

PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):IV4:(?:front)?\d+)\}\{\}')
ROOT = Path(__file__).resolve().parent
require = c.require
FIELDS = ['阶段', '版本', '原页标记', '修订后字符位次', '原值', '新值']


def table(n, name, digest):
    content = c.read(ROOT / name)
    require(base.sha(content) == digest, ('校读表指纹不符', n))
    reader = csv.reader(io.StringIO(content))
    require(next(reader) == FIELDS, ('校读表列名', n))
    rows = list(reader)
    require(all(len(row) == 6 and row[0] == str(n) for row in rows), ('校读表行', n))
    require({row[1] for row in rows} == {'合订', '分卷'}, ('版本不全', n))
    return rows


def undo(v, rows, n, version):
    firstrow, *edits = [r for r in rows if r[1] == version]
    require(firstrow[2:4] == ['全册', 'SHA256'] and base.sha(v) == firstrow[5], (n, version, '修订本指纹'))
    limit = len(v)
    require(edits, ('缺校读记录', n))
    for _, _, target, at, was, now in reversed(edits):
        i = int(at)
        before, after = json.loads(was), json.loads(now)
        require(isinstance(before, str) and isinstance(after, str) and before != after, ('增量', n, i))
        require(0 <= i <= i + len(after) <= limit and v.startswith(after, i), ('内容或位次', n, version, i))
        require(list(PAGE.finditer(v[:i]))[-1][1] == target, ('原页位置', n, version, i))
        v = v[:i] + before + v[i + len(after):]
        limit = i
    require(base.sha(v) == firstrow[4], (n, version, '前本指纹'))
    return v


def check(path, strict, sources, edits, required):
    active = edits[-1][0] if required is None else required
    if active <= 1210:
        return first.verify(path, strict, sources, active)
    require(active in {t[0] for t in edits}, ('未知阶段', active))
    book = c.read(path)
    version = base.kind(book)
    before = c.fascicle(book)
    current = v = c.logical_text(before)
    entries = c.register(current)
    for n, name, digest in reversed(edits):
        if n <= active:
            v = undo(v, table(n, name, digest), n, version)
    require(book.count(before) == 1, '分册起止不唯一')
    prior = book.replace(before, v, 1)
    require(c.logical_text(c.fascicle(prior)) == v, '复原稿边界有变')
    with tempfile.TemporaryDirectory() as td:
        copy = Path(td) / 'earlier.tex'
        copy.write_bytes(prior.encode('utf8'))
        first.verify(copy, True, sources, 1210)
    if version == '合订':
        report = c.sourcecheck(book, base.cleanlinks(current))
        require(not report['bad'], ('链接目标不唯一或缺失', report['bad'][:10]))
    else:
        base.volume_links(book, current)
    links, labels, targets, own = map(len, base.refs(current))
    require(len(entries['paragraphs'])==739, '编号正文数')
    print('R%d %s第四分册复验通过。编号正文 739，普通链接 %d，标签引用 %d，显式目标 %d，标签 %d。'
          % (active, version, links, labels, targets, own))


EDITS = ((1493, 'after1493.csv', '6cedb1d4999b1d9a47781f2cbdb605f4d79d9401ebfd808cb39c59d6af9549a6'),)


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    base.main(verify)
