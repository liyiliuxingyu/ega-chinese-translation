"""复验第四章第二分册的术语、算例和历次补证。同目录须有此前程序与原表。"""
import csv
import io
import json
import tempfile
from pathlib import Path

import check_iv2 as c
import check_iv2_1158 as base
import check_iv2_1218 as first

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
        require(list(c.PAGE.finditer(v[:i]))[-1][1] == target, ('原页位置', n, version, i))
        v = v[:i] + before + v[i + len(after):]
        limit = i
    require(base.sha(v) == firstrow[4], (n, version, '前本指纹'))
    return v


def check(path, strict, sources, edits, required):
    active = edits[-1][0] if required is None else required
    if active <= 1218:
        return first.verify(path, strict, sources, active)
    require(active in {t[0] for t in edits}, ('未知阶段', active))
    book = c.read(path)
    version = base.version(book)
    v = base.text(book)
    data, bound = c.audit(book)
    require(bound == (version == '合订'), '分卷标志不符')
    total = base.counts(data)
    for n, name, digest in reversed(edits):
        if n <= active:
            v = undo(v, table(n, name, digest), n, version)
    start = book.index('% BEGIN fascicle2-cover.tex')
    end = book.index('% END section7-body.tex')
    prior = book[:start] + v + book[end:]
    require(base.text(prior) == v, '复原稿边界有变')
    with tempfile.TemporaryDirectory() as td:
        copy = Path(td) / 'earlier.tex'
        copy.write_bytes(prior.encode('utf8'))
        first.verify(copy, True, sources, 1218)
    print('R%d %s复验通过，第二分册原页 228 面，条目 569 条，链接 %d 处。' % (active, version, total))


EDITS = ((1437, 'after1437.csv', '849b4b675e77021c90984a204fc64a432357e23ff48c3aa4d409b44831ec3ef7'),)


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    base.main(verify)
