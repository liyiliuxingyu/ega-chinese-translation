"""Reproduce the two user-supplied intermediate TeX witnesses without replacing files."""
from pathlib import Path
import argparse
import json
from build import BASE, digest, ORIGINAL
HERE=Path(__file__).resolve().parent
EXPECTED={97:ORIGINAL,98:'798e6b58cd6f0d5a0b5423c412a90adda257745dcc0cb7f3f21ba850a9607da1',
    99:'356c259b40ffebd6b5ffd6b30571120f4263cdf811e2e07f7b5d7e5a8c2b920b'}

def restore(n=99):
    if n not in EXPECTED:raise ValueError(n)
    data=BASE.read_bytes()
    if digest(data)!=EXPECTED[97]:raise ValueError('第 97 版底稿校验失败')
    for k in range(98,n+1):
        doc=json.loads((HERE/f'v{k}.json').read_bytes())
        if doc['source']!=digest(data):raise ValueError(k)
        parts=data.decode('utf8').splitlines(keepends=True)
        last=len(parts)
        for a,b,s in reversed(doc['edits']):
            if not 0<=a<=b<=last:raise ValueError((a,b))
            parts[a:b]=[s]
            last=a
        data=''.join(parts).encode('utf8')
        if EXPECTED[k]!=digest(data) or doc['target']!=digest(data):raise ValueError(k)
    return data

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--out',type=Path,default=Path('restored'))
    opts=cli.parse_args()
    for n in [98,99]:
        dest=opts.out/f'EGA_v{n}'/'single.tex'
        data=restore(n)
        dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.exists():
            if data!=dest.read_bytes():raise ValueError('已有不同稿件，另选目录')
        else:
            with dest.open('xb') as f:f.write(data)
        print(dest,digest(dest.read_bytes()))
