"""Apply a bounded set of Unicode edits to unique, verified TeX intervals."""
import hashlib
import json
from pathlib import Path

def digest(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def apply(book, stage):
    data = json.loads(Path(__file__).with_name(stage+'.json').read_text('utf-8'))
    for item in data:
        key = item['anchor']
        if book.count(key) != 1:
            raise ValueError(('无法唯一定位',key))
        a = book.index(key)
        b = a + item['length']
        old = book[a:b]
        if digest(old) != item['source']:
            raise ValueError(('内容已变，请对读',key))
        result = []
        last = 0
        for left,right,s in item['edits']:
            if not last <= left <= right <= len(old):
                raise ValueError('校订范围重叠或越界')
            result.extend((old[last:left],s))
            last = right
        result.append(old[last:])
        new = ''.join(result)
        if digest(new) != item['target']:
            raise ValueError(('校订后摘要不符',key))
        book = book[:a] + new + book[b:]
    return book
