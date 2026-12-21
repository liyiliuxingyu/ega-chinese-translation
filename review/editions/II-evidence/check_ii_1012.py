"""复核第二卷（8.10.7）后补证。沿用 R996 及更早版本的只读检查。"""
import argparse
from collections import Counter
import json
from pathlib import Path

import check_ii_996 as old

require = old.require
base = old.base
MARK = '译者补证（形式分裂条件的省略，待外审）。'
EXTRA = 'new:IV-18:18.12.12'
COUNT = dict.fromkeys(
    ['para:1:'+s for s in ('9.2.2','9.4.2','9.4.7')] +
    ['para:2:'+s for s in ('4.5.2','4.6.4','4.6.6','5.1.2','5.1.10','8.9.4',
                           '8.10.1','8.10.2','8.10.3','8.10.4','8.10.6','8.10.7')], 1)
COUNT.update({'para:2:8.10.1':2, 'para:2:8.10.6':2})


def baseline(bound):
    """合订稿的序号用于定位。完成全部增补后，才略去分卷无需核对的跨卷引文。"""
    patches = old.updates()
    tables = {key:old.baseline(key, True, patches) for key in base.TABLES}
    expected = {('blocks','186.05','新增'), ('references',EXTRA,'新增')}
    expected.update(('references',k,f) for k in COUNT for f in ('次数','引用所在文件页','引文指纹'))
    expected.update(('page_details','186',f)
                    for f in ('另段题签数','无号行间式起数','行内定界符数','源码指纹'))
    for patch in old.prior.readrows('after1012.csv'):
        name, ident, field = patch['表'], patch['标识'], patch['字段']
        key = (name, ident, field)
        require(key in expected, ('增补字段未登记或重复', key))
        expected.remove(key)
        rows = tables[name]
        i = int(patch['合订稿序号'])-1
        pk = base.TABLES[name]
        before, after = patch['原值'], patch['新值']
        require(before != after and 0 <= i < len(rows), ('无变化或行号越界', key))
        if field == '新增':
            row = json.loads(after)
            require(not before and row[pk]==ident and all(x[pk]!=ident for x in rows), ('新增标识',key))
            if name == 'blocks':
                require(row['题签']==MARK and row['前一条头']=='8.10.7' and row['文件页']=='186',
                        '补证题签或位置')
            else:
                require(row['范围']=='跨卷' and row['次数']=='1' and row['引用所在文件页']=='186',
                        '第四卷引文')
            rows.insert(i,row)
        else:
            row = rows[i]
            require(row[pk]==ident and row[field]==before, ('与 R996 不符',key))
            if field=='次数':
                require(int(after)-int(before)==COUNT[ident], ('引文增量',ident))
            if field=='另段题签数':
                require(int(after)==int(before)+1, '题签数')
            row[field] = after
    require(not expected, ('增补字段缺失',expected))
    if not bound:
        tables['references'] = [row for row in tables['references'] if row['范围']=='本卷']
        tables['unlinked'] = []
        tables['corrigenda'] = []
    return tables


def verify(path,strict=False,sources=None,pixels=False,required=None):
    require(not pixels or sources is not None,'位图核验需要 --sources')
    book = old.prior.read(path)
    v = old.prior.volume(book)
    if MARK not in v:
        require(required is None,'未找到（8.10.7）的新补证')
        return old.verify(path,strict,sources,pixels)
    require(v.count(MARK)==1 and all(v.count(s)==1 for s in old.MARKERS),'补证或 R996 四处增订重缺')
    data,bound,before = base.audit(book)
    require(not before,'缺 R992 逐页提示')
    expected = baseline(bound)
    changes = []
    for name, rows in data.items():
        require(len(rows)==len(expected[name]), (name,'记录数变化'))
        for i,(r,prior) in enumerate(zip(rows,expected[name]),2):
            require(r.keys()==prior.keys(), (name,i,'字段变化'))
            for field,value in r.items():
                if value==prior[field]:
                    continue
                if field in ('引文指纹','源码指纹'):
                    changes.append((name,i))
                else:
                    raise ValueError((name,i,field,value,prior[field]))
    if changes:
        print('请核对以下指纹',changes)
        require(not strict,'严格模式下不接受未确认的变动')
    old.check_regions(sources,pixels)
    totals = Counter()
    for r in data['references']:
        totals[r['范围']]+=int(r['次数'])
    require(totals['本卷']==3093 and totals['跨卷']==(1005 if bound else 0),'引文次数变化')
    print('合订稿' if bound else '第二卷','R1012 复验通过。文件页 219，条头 559，页下注 415，',
          '题签',len(data['blocks']),'引文',sum(totals.values()),'已比对位图' if pixels else '未启用位图核验')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description='检查第二卷历次增补，须与旧脚本和各表同目录使用。')
    parser.add_argument('book',type=Path,help='合订稿或第二卷主 TeX 文件')
    parser.add_argument('--strict',action='store_true',help='同时核验指纹')
    parser.add_argument('--sources',type=Path,help='法文原件目录')
    parser.add_argument('--pixels',action='store_true',help='另验 R996 的 13 处位图，须安装 pypdfium2 和 Pillow')
    parser.add_argument('--revision',type=int,choices=[1012],help='要求书稿包含本次补证')
    args = parser.parse_args()
    verify(args.book,args.strict,args.sources,args.pixels,args.revision)
