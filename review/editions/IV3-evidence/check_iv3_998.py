"""增核第四章第三分册（11.3.12）的另证。与 R988 原表及脚本同目录使用。
python review/editions/IV3-evidence/check_iv3_998.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 998
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re

import check_iv3_more as base

require = base.require
HOME = Path(__file__).resolve().parent
MARKS = ((998, '译者另证（一次取有限个系数，待外审）'),)
TOTAL = {988:(5016, 4270), 998:(5021, 4274)}
SUPPLEMENTS = ((998, HOME/'after998.csv', 20),)
KEYS = {'pages':'目标', 'references':'目标', 'formula_rows':'式序',
        'footnotes':'注序', 'bibliography':'目标'}
SOURCES = {'EGAIII.1.pdf':'50aa0f675c08217fe7c97b00f0610fea719acff4c828a25401e5c72d9ce793d4'}


def marker(v, marks):
    body = re.sub(r'\s+', '', base.LINK.sub('', base.clean(v)))
    seen = [body.count(m) for _,m in marks]
    require(seen == sorted(seen, reverse=True) and max(seen) <= 1, '阶段标识缺失或重复')
    return marks[sum(seen)-1][0] if any(seen) else 988


def baseline(stage, bound, supplements):
    tables = {name:base.baseline(name,True,False) for name in base.TABLES}
    index = {t:{r[key]:r for r in tables[t]} for t,key in KEYS.items()}
    seen = set()
    for revision,path,n in supplements:
        if revision > stage:
            continue
        with path.open(encoding='utf-8-sig',newline='') as f:
            changes = list(csv.DictReader(f))
        require(len(changes)==n, '增补条目数不符 '+path.name)
        for row in changes:
            t,ident,field = row['表'],row['标识'],row['字段']
            old,new = row['原值'],row['新值']
            k = revision,t,ident,field
            require(int(row['阶段'])==revision and k not in seen and old!=new,('增补表错误',k))
            seen.add(k)
            if field=='新增':
                require(not old,('新增行误列原值',k))
                entry = json.loads(new)
                require(entry.keys()==tables[t][0].keys(),('新行列名不符',k))
                if t=='headings':
                    pos = int(ident)-1
                    require(0<=pos<=len(tables[t]) and entry['标识序']==ident,('题签位置不符',k))
                    tables[t].insert(pos,entry)
                    for j,item in enumerate(tables[t],1):
                        item['标识序']=str(j)
                else:
                    require(t=='references' and entry['目标']==ident and ident not in index[t],
                            ('新引文条目重缺',k))
                    index[t][ident]=entry
            else:
                item = index[t][ident]
                require(item[field]==old,('前版字段不符',k))
                item[field]=new
    refs = index['references']
    tables['references'] = [refs[k] for k in sorted(refs) if bound or refs[k]['范围']!='跨卷']
    return tables


def check(book, strict, sources, marks, totals, supplements, required=None):
    text = base.prior.read(book)
    stage = marker(base.prior.fascicle(text),marks)
    require(required is None or required==stage,('指定校次和正文不符',required,stage))
    if stage==988:
        if required:
            require(not re.search(
                r'\\src\{\\hyperlink\{orig:IV\.3:(\d+)\}\{\1\} 至 (\d+)\}',text), '指定逐页提示，实为旧稿')
        return base.verify(book,strict,sources)
    actual,bound,before = base.audit(text)
    require(not before,'R988 后应有逐页提示')
    base.check_witness(actual)
    expected = baseline(stage,bound,supplements)
    changed = []
    for name,rows in actual.items():
        require(len(expected[name])==len(rows),(name,'行数不符'))
        for j,(new,old) in enumerate(zip(rows,expected[name]),2):
            require(new.keys()==old.keys(),(name,j,'列名不符'))
            for key,value in new.items():
                if old[key]==value:
                    continue
                if key=='源码指纹':
                    changed.append((name,j))
                else:
                    raise ValueError((name,j,key,value,old[key]))
    if changed:
        print('待复核的源码指纹',changed)
        require(not strict,'严格模式不接受未经复核的内容变动')
    if sources:
        keys = {r['原件']:r['SHA256'] for r in base.prior.load_rows('sources.csv')}
        for name,digest in {**keys,**SOURCES}.items():
            h = hashlib.sha256()
            with (sources/name).open('rb') as f:
                for block in iter(lambda:f.read(1<<20),b''):
                    h.update(block)
            require(h.hexdigest()==digest,'原件指纹变化 '+name)
    total = sum(int(r['次数']) for r in actual['references'])
    require(total==totals[stage][0 if bound else 1], '引文总数不符')
    print('合订稿' if bound else '第四卷', 'R'+str(stage),
          '第三分册复核通过。254 面，524 条，719 注，105 道带号式，27 图，引文',total)


def verify(book, strict=False, sources=None, required=None):
    check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


def main(run):
    q = argparse.ArgumentParser(description='复查第四章第三分册及其增补')
    q.add_argument('book',type=Path)
    q.add_argument('--strict',action='store_true',help='校验源码指纹')
    q.add_argument('--sources',type=Path,help='原件所在目录')
    q.add_argument('--revision',type=int,help='指定本分册的核验轮次')
    args = q.parse_args()
    run(args.book,args.strict,args.sources,args.revision)


if __name__=='__main__':
    main(verify)
