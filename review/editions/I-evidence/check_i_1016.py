"""增核有限覆盖上的定义理想。

从仓库根目录运行
python review/editions/I-evidence/check_i_1016.py BOOK.tex --strict --sources archive_20261121/03_sources
"""
import argparse
import hashlib
import json
from pathlib import Path

import check_i_1000 as old

base = old.base
require = base.require
KEYS = dict(old.KEYS,footnotes='注序')
FIRST = r'译者反例（回答（\hyperlink{para:1:10.5.3}'
# 依次列出题签、差异字段数、文件页、合订引文数、卷内引文数。
STEPS = {1016: ('有限覆盖上定义理想的构造，待外审',36,{'186'},2777,2695)}
# 旧表中的原件记录由审读者填写，不能由 TeX 单独重算。
MANUAL = {k:{'原图核记','原页部位','校样文件页'} for k in ('equations','subitems')}
MANUAL.update({k:MANUAL['equations']|{'所属条'} for k in ('diagrams','footnotes')})
MANUAL['pages'] = {'底表审况','底表数学校核','底表译况','底表轮次','本轮直接证据','校样文件页'}
MANUAL['bibliography'] = {'原图核记','文件页','校样文件页'}
MANUAL['references'] = set()


def expected(bound,steps):
    data = old.expected(True)
    index = {t:{r[k]:r for r in data[t]} for t,k in KEYS.items()}
    for n,(_,count,pages,_,_) in steps.items():
        seen = set()
        for line in base.table('after'+str(n)):
            tag = (line['表'],line['标识'],line['字段'])
            tab,ident,field = tag
            before,after = line['原值'],line['新值']
            require(tag not in seen and before!=after,('重复或没有变化',n,tag))
            seen.add(tag)
            if field=='新增':
                row = json.loads(after)
                require(tab=='references' and row['目标']==ident and not before and ident not in index[tab],
                        ('新增条目不符',n,tag))
                index[tab][ident] = row
            else:
                row = index[tab][ident]
                require(row[field]==before,('与增补前的记录不符',n,tag))
                row[field] = after
        require(len(seen)==count and {i for t,i,f in seen if t=='pages'}==pages,
                ('增补项目数或文件页有变',n))
    refs = index['references']
    data['references'] = [refs[t] for t in sorted(refs) if bound or refs[t]['范围']=='卷内']
    return data


def check(book,strict,sources,required,steps):
    s = base.read(book)
    v = base.split(s)
    flags = [v.count(FIRST)]+[v.count(m[0]) for m in steps.values()]
    require(max(flags)<=1 and flags==sorted(flags,reverse=True),'题签重复或缺少前一轮')
    used = {k:step for (k,step),hit in zip(steps.items(),flags[1:]) if hit}
    n = max(used,default=1000 if flags[0] else 916)
    require(required is None or n==required,('指定轮次与第一卷不符',required,n))
    if not used:
        return old.verify(book,strict,sources)
    data,bound = base.audit(s)
    prior = expected(bound,used)
    changed = []
    for name,rows in data.items():
        require(len(rows)==len(prior[name]),name+' 行数有变')
        for i,(row,ref) in enumerate(zip(rows,prior[name]),2):
            require(row.keys()==ref.keys()-MANUAL[name] and MANUAL[name]<=ref.keys(),
                    (name,i,'字段有变'))
            for field,value in row.items():
                if ref[field]==value:
                    continue
                if field=='源码指纹':
                    changed.append((name,i))
                else:
                    raise ValueError((name,i,field,value,ref[field]))
    if changed:
        print('请核对以下记录',changed)
        require(not strict,'严格模式不接受未经核准的变化')
    if sources:
        for row in base.table('sources'):
            h = hashlib.sha256()
            with (sources/row['原件']).open('rb') as f:
                for part in iter(lambda:f.read(1<<20),b''):
                    h.update(part)
            require(h.hexdigest()==row['SHA256'],'底本变化 '+row['原件'])
    links = sum(int(r['次数']) for r in data['references'])
    require(links==steps[n][3 if bound else 4],'引文总数变化')
    print('合订稿' if bound else '第一卷','R'+str(n),'复验通过，227 面，显式链接',links)


def verify(book,strict=False,sources=None,required=None):
    check(book,strict,sources,required,STEPS)


def main(run):
    cli = argparse.ArgumentParser(description='第一卷分轮复验。各轮脚本和表需在同一目录。')
    cli.add_argument('book',type=Path,help='第一卷或合订稿的主 TeX 文件')
    cli.add_argument('--strict',action='store_true',help='同时核对源码指纹')
    cli.add_argument('--sources',type=Path,help='法文底本目录')
    cli.add_argument('--revision',type=int,help='要求指定的第一卷核验轮次')
    args = cli.parse_args()
    run(args.book,args.strict,args.sources,args.revision)


if __name__=='__main__':
    main(verify)
