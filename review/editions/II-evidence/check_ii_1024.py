"""增核第二卷译者补证（去顶点锥上同构的延拓，待外审）。
复验请在仓库根目录执行
python review/editions/II-evidence/check_ii_1024.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1024
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

import check_ii_1012 as prior

base = prior.base
old = prior.old
require = prior.require
STEPS = {
    1024: ('译者补证（去顶点锥上同构的延拓，待外审）。', 21, 3099, 1005,
           '899e2ea9dcf9f337912e6c1521a64bbf500ed6d8be39af52fbc69cd1ad05d6aa'),
}


def tables_at(bound, steps):
    """先合并历次合订稿增补，最后再筛出分卷数据。"""
    tables = prior.baseline(True)
    for n, (mark, count, _, _, digest) in steps.items():
        name = f'after{n}.csv'
        txt = Path(__file__).with_name(name).read_text(encoding='utf-8')
        require(hashlib.sha256(txt.encode('utf-8')).hexdigest()==digest, '增补表指纹变化 '+name)
        patches = old.prior.readrows(name)
        require(len(patches)==count, '行数不符 '+name)
        seen = set()
        for patch in patches:
            tab, ident, field = patch['表'], patch['标识'], patch['字段']
            key = tab, ident, field
            rows = tables[tab]
            i = int(patch['合订稿序号'])-1
            pk = base.TABLES[tab]
            before, after = patch['原值'], patch['新值']
            require(key not in seen and before!=after and 0<=i<=len(rows), ('增补项有误',n,key))
            seen.add(key)
            if field=='新增':
                row = json.loads(after)
                require(not before and row[pk]==ident and all(x[pk]!=ident for x in rows),
                        ('新增标识',n,key))
                rows.insert(i,row)
            else:
                require(i<len(rows) and rows[i][pk]==ident and rows[i][field]==before,
                        ('与前版不符',n,key))
                rows[i][field] = after
        require(sum(r['题签']==mark for r in tables['blocks'])==1, ('新题签重缺',n))
    if not bound:
        tables['references'] = [r for r in tables['references'] if r['范围']=='本卷']
        tables['unlinked'] = []
        tables['corrigenda'] = []
    return tables


def baseline(bound):
    return tables_at(bound, STEPS)


def check(path, strict, sources, pixels, required, steps):
    require(not pixels or sources is not None, '位图核验需要 --sources')
    book = old.prior.read(path)
    v = old.prior.volume(book)
    chosen = {}
    for n, info in steps.items():
        count = v.count(info[0])
        require(count<=1, ('新增题签重复',n))
        if count:
            chosen[n] = info
    require(list(chosen)==list(steps)[:len(chosen)], '新版题签不齐')
    if not chosen:
        require(required in (None,1012), '未找到指定阶段')
        return prior.verify(path, strict, sources, pixels, required)
    n = max(chosen)
    require(required in (None,n), ('与指定阶段不符',n,required))
    require(v.count(prior.MARK)==1 and all(v.count(s)==1 for s in old.MARKERS),
            '缺少旧版增订或有重复')
    data, bound, before = base.audit(book)
    require(not before, '缺 R992 逐页提示')
    expected = tables_at(bound, chosen)
    changes = []
    for name, rows in data.items():
        require(len(rows)==len(expected[name]), (name,'记录数变化'))
        for i,(r,record) in enumerate(zip(rows,expected[name]),2):
            require(r.keys()==record.keys(), (name,i,'字段变化'))
            for field,value in r.items():
                if value==record[field]:
                    continue
                if field in ('引文指纹','源码指纹'):
                    changes.append((name,i))
                else:
                    raise ValueError((name,i,field,value,record[field]))
    if changes:
        print('请核对以下指纹',changes)
        require(not strict, '严格模式下不接受未确认的变动')
    old.check_regions(sources,pixels)
    totals = Counter()
    for r in data['references']:
        totals[r['范围']]+=int(r['次数'])
    _,_,local,cross,_ = chosen[n]
    require(totals['本卷']==local and totals['跨卷']==(cross if bound else 0), '引文次数变化')
    print('合订稿' if bound else '第二卷', f'R{n} 复验通过。文件页 219，条头 559，页下注 415，',
          '题签',len(data['blocks']),'引文',sum(totals.values()),'已比对位图' if pixels else '未启用位图核验')


def verify(path, strict=False, sources=None, pixels=False, required=None):
    check(path,strict,sources,pixels,required,STEPS)


def main(run):
    parser = argparse.ArgumentParser(description='检查第二卷历次增补，须与旧脚本和各表同目录使用。')
    parser.add_argument('book',type=Path,help='合订稿或第二卷主 TeX 文件')
    parser.add_argument('--strict',action='store_true',help='同时核验指纹')
    parser.add_argument('--sources',type=Path,help='法文原件目录')
    parser.add_argument('--pixels',action='store_true',help='另验 R996 的 13 处位图，须安装 pypdfium2 和 Pillow')
    parser.add_argument('--revision',type=int,help='要求指定的第二卷核验轮次')
    args = parser.parse_args()
    run(args.book,args.strict,args.sources,args.pixels,args.revision)


if __name__=='__main__':
    main(verify)
