"""第二卷核验增补。只读，依赖同目录的 check_ii.py 和 R878 各表。"""
import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import hashlib
from pathlib import Path
import re

import check_ii as prior

require = prior.require
UNNUMBERED = {1, 201, 203, 209, 213}
NAMES = ['leaf:II:'+str(i) if i in UNNUMBERED else 'orig:II:'+str(i+3) for i in range(1, 220)]
PRINTED = {i+3 for i in range(1, 220) if i not in UNNUMBERED}
PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):II:\d+)\}\{\}')
ITEM = re.compile(r'\\ega(par|statement)\{([\d.]+)\}')
NOTE = re.compile(r'\\(origfootnote|transnote|footnote)\{')
BRACE = re.compile(r'\\[{}\\]|[{}]')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
ENTRY = re.compile(r'\d+\.\d+\.\d+(?:\.\d+)?')
HEAD = re.compile(r'(?m)^\\(?:chapter|(?:sub)?section|unnumberedchapter)(?:\[[^\]]+\])?'
                  r'\{(.+?)\}\\hypertarget\{((?:heading:2|back:II):[^{}]+)\}\{\}')
MARKER = re.compile(r'\\(?:textbf|textit)\{(?=译者|译注|编者|合订编者|作者)')
DISPLAY = re.compile(r'\\begin\{(equation\*?|align\*?)\}[\s\S]*?\\end\{\1\}|(?<!\\)\\\[[\s\S]*?(?<!\\)\\\]')
# 页首紧接条号，按相邻两页原图判断。左列键是条号，值是有该条号的原印页。
TOPS = {'2.7.9.1':41, '2.8.12':46, '2.8.14':47, '2.8.15':48, '4.1.4':72,
        '5.5.2':104, '6.4.4':122, '6.7.1':136, '7.1.9':141, '7.4.12':151}
LAST = {'4.3.4':77, '7.1.2':138, '8.10.2':185}
# 据原印目录第 213、214、215 页重读。
TOC = [
    [5,5,5,6,8,9,12,14,14,19,19,23,25,28,30,36,38,41,48,49,49,54,56,59,61,64,65,69],
    [71,71,72,76,78,83,89,94,94,97,99,100,103,106,110,110,114,116,120,125,130,135,
     138,138,141,143,148,152,152,157,162,168,169,171],
    [173,177,182,184,189,191,195,197,205,207,209,217]]
# 据第三章第二分册原印累计第 218、220、221 页及第四章第四分册第 345 页。
CORR = [
    ('1.5.2',12,'17'), ('4.2.7',75,'倒16'), ('5.2.1',97,'倒16、倒8'),
    ('5.3.6',100,'16'), ('6.2.7',116,'倒9'), ('6.6.5',132,'倒15'),
    ('7.4.12',151,'1'), ('8.1.4',154,'15'), ('8.10.5',187,'倒17'),
    ('1.7.8',16,'倒10后'), ('1.7.10',17,'10、12、16至17'), ('1.7.12',18,'增补'),
    ('4.2.6',75,'7、8'), ('4.6.13',92,'7'), ('5.2.2',98,'16'),
    ('6.2.3',115,'倒18后'), ('6.4.3',121,'末9行'),
    ('3.3.2',58,'1、6'), ('4.1.1',71,'8'), ('5.4.5',102,'6'),
    ('5.4.8',102,'倒4前的图、倒4'), ('6.4.4',122,'1'), ('6.4.7',122,'倒14'),
    ('6.5.2',127,'5、15')]
RULES = {
    (12,'1.5.2'):'清单二 A 的定位文字，另有清单链接。',
    (97,'5.2.1'):'清单二 A 链接的题签。',
    (98,'3.7.3'):'外书 T 的引文。', (98,'4.17.1'):'外书 G 第二章的引文。',
    (98,'4.5.1'):'外书 G 第一章的引文。', (129,'6.5.4'):'译者反例的标题。',
    (137,'3.6.6'):'原引及其辨误，第一章缺此条号，译注另链（I，3.6.5）。',
    (174,'8.2.7.4'):'保留校记中的原误引，正文另链（8.7.2.4）。',
    (179,'2.3.5.1'):'原引及其辨误，第三章无此编号。'}
TABLES = {'items':'条号', 'annotations':'脚注序', 'blocks':'标识', 'references':'目标',
          'heading_pairs':'目标', 'bibliography':'文献号', 'corrigenda':'勘误目标',
          'page_details':'文件页', 'unlinked':'原印页与编号'}


def clean(t):
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', t)


def digest(t):
    return hashlib.sha256(re.sub(r'\s+', '', LINK.sub('', t)).encode()).hexdigest()


def group(s, start):
    require(s[start-1:start] == '{', '缺起始括号 '+s[start-12:start+32])
    depth = 1
    for m in BRACE.finditer(s, start):
        depth += int(m[0] == '{') - int(m[0] == '}')
        if not depth:
            return s[start:m.start()]
    raise ValueError('分组未闭合 '+s[start:start+52])


def location(n):
    return dict(文件页=str(n), 原印页='未印' if n in UNNUMBERED else str(n+3))


def targets(book, bound, v):
    full = clean(book)
    keys = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', full))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', full))
    keys.update('errata:I:'+q for q in re.findall(r'\\erritem\{([^{}]+)\}', full))
    if bound:
        blocks = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', full)
        for scope, body in zip(blocks[1::2], blocks[2::2]):
            keys.update('new:'+scope+':'+q for q in re.findall(r'\\ega[ps]\{([\d.]+)\}', body))
        cuts = [book.index('% BEGIN '+f) for f in (
            'text/ch0_01_07.tex', 'text/ch1.tex', 'text/ch2.tex',
            'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')]
        for chapter, (a,b) in enumerate(zip(cuts,cuts[1:])):
            keys.update('para:'+str(chapter)+':'+m[2] for m in ITEM.finditer(clean(book[a:b])))
        keys.update('errIII:'+q for q in re.findall(r'\\errIII\{([^{}]+)\}',full))
    else:
        keys.update('para:2:'+m[2] for m in ITEM.finditer(v))
    return keys,labels


def entries(v, page, keys, data):
    main = defaultdict(list)
    found = {}
    pos = []
    by_number = {}
    for m in ITEM.finditer(v):
        n = page(m.start())
        title = '条' if m[1]=='par' else group(v,m.end()+1)
        end = m.end() + (0 if m[1]=='par' else len(title)+2)
        tail = PAGE.match(v,end+int(v[end:end+1]=='\n'))
        num = m[2]
        if tail:
            found[num] = int(tail[1].split(':')[-1])
            require(found[num]==n+4, '相邻页 '+num)
        p = found.get(num,n+3)
        t = 'para:2:'+num
        require(keys[t]==1 and num not in by_number,'第二章条头重缺 '+num)
        if num.count('.')==2:
            pref,k = num.rsplit('.',1)
            main[pref].append(int(k))
        pos.append(m.start())
        note = '目标紧随条头，条号和正文同在新页首。' if tail else ''
        if num in LAST:
            require(p==LAST[num],'原页末条号 '+num)
            note = '条号与首句前段同在此页末，余文在下一页。'
        item = dict(location(p-3), 条号=num, 体裁=title, 目标=t,
                    条头前页标=str(n+3), 页界校记=note)
        by_number[num] = item
        data['items'].append(item)
    require(found==TOPS and set(LAST)<=set(by_number),'条头与新页目标的相对位置改变')
    require(len(by_number)==559 and sum(len(a) for a in main.values())==541,'第二章条号总数')
    require(all(seq==list(range(1,len(seq)+1)) for seq in main.values()),'三层条号有缺')
    prior.identifiers(v)
    old = prior.readrows('paragraphs.csv')
    require(len(old)==18 and all(by_number[r['正文条号']]['条头前页标']==r['原印页']
                                for r in old),'四层条号同旧表不一致')
    return pos,by_number


def notes(v, page, pos, data):
    items = data['items']
    def near(i):
        j = bisect_right(pos,i)
        return items[j-1]['条号'] if j and page(i)<201 else ''
    spans = []
    origin = []
    for j,m in enumerate(NOTE.finditer(v),1):
        s = group(v,m.end())
        n = page(m.start())
        end = m.end()+len(s)+1
        require(page(end-1)==n,'脚注跨原页')
        spans.append((m.start(),end))
        kind = m[1]
        if kind=='origfootnote':
            role = '初印作者原注'
            origin.append((n+3,near(m.start())))
        elif kind=='transnote':
            role = '译注'
        else:
            role = re.sub(r'^(?:\\interlinepenalty=10000\\relax)?(?:\\textbf\{)?','',s).split('。')[0]
            require(role.startswith(('译者','作者')) and len(role)<=14,'待辨脚注 '+role)
        data['annotations'].append(dict(location(n),脚注序=str(j),形式=kind,标识=role,
                前一条头=near(m.start()),源码指纹=digest(m[0]+s+'}')))
    require(len(spans)==415 and origin==[(124,'6.4.9'),(157,'8.2.2')],'脚注或初印原注位置变化')
    starts = [a for a,_ in spans]
    cnt = Counter()
    for m in MARKER.finditer(v):
        i = bisect_right(starts,m.start())
        if i and spans[i-1][1]>m.start():
            continue
        s = group(v,m.end())
        n = page(m.start())
        cnt[n] += 1
        title = LINK.sub('',s)
        data['blocks'].append(dict(location(n),标识='%d.%02d'%(n,cnt[n]),
                前一条头=near(m.start()),题签=title,源码指纹=digest(s)))


def links(v, page, keys, labels, bound, before, data):
    local = set(re.findall(r'\\(?:hypertarget|label)\{([^{}]+)\}',v))
    local.update(z['目标'] for z in data['items'])
    local.update('errata:I:'+q for q in re.findall(r'\\erritem\{([^{}]+)\}',v))
    refs = defaultdict(list)
    for m in LINK.finditer(v):
        t = m[1] or m[2]
        s = group(v,m.end()+1)
        require((keys if m[1] else labels)[t]==1,'链接目标重缺 '+t)
        if ENTRY.fullmatch(s):
            require(s==t.rsplit(':',1)[1],'显示条号与目标不符 '+s+' '+t)
        if t in NAMES:
            require((s.isdigit() and int(s) in PRINTED and t=='orig:II:'+s) or
                    (t,s)==('orig:II:207','记号索引'),'印页目标不合 '+t+' '+s)
        if t.startswith(('ref:II:','bib:ii:')):
            require(s=='['+t.split(':')[-1]+']','书目指引 '+s)
        require(bound or t in local,'分卷遗留跨卷链接 '+t)
        refs[t].append((page(m.start()),s))
    for t,seq in sorted(refs.items()):
        data['references'].append(dict(目标=t,范围='本卷' if t in local else '跨卷',
            次数=str(len(seq)),引用所在文件页=' '.join(str(n)for n,_ in seq),引文指纹=digest(repr(seq))))
    origin = set(refs)&set(NAMES)
    require(len(origin)==(69 if before else 214),'实际被链接的原页数有变')
    union = set()
    for j,m in enumerate(re.finditer(r'\\src\{',v),1):
        s = group(v,m.end())
        prefix = '第二卷，' if j==69 else ''
        if before:
            mm = re.fullmatch(prefix+r'(\d+)(?:(?:--|—)(\d+))?',s)
            require(mm,'未展开的页码提示有误 '+s)
            pp = list(range(int(mm[1]),int(mm[2] or mm[1])+1))
        else:
            pp = list(map(int,re.findall(r'\\hyperlink\{orig:II:(\d+)\}\{\1\}',s)))
            require(pp and pp==list(range(pp[0],pp[-1]+1)) and
                    s==prefix+'、'.join(r'\hyperlink{orig:II:%d}{%d}'%(p,p) for p in pp),'逐页提示有误 '+s)
        require(page(m.start())+3==pp[0],'提示起页不符 '+s)
        union.update(pp)
    require(v.count(r'\src{')==69 and union==PRINTED,'页码提示总数或范围有变')
    if bound:
        hits = Counter()
        for m in re.finditer(r'\\(?:hyperlink\{[^{}]*\}|hyperref\[[^\]]+\])\{\d+(?:\.\d+)+\}'
            r'|\\(?:egastatement|egapar|erritem|tag)\{[\d.]+\}|\\(?:label|hypertarget|hyperlink)\{[^{}]+\}'
            r'|\\hyperref\[[^\]]+\]|(?<![\d.])(\d+\.\d+\.\d+(?:\.\d+)?)(?![\d.])',v):
            if m[1]:
                hits[page(m.start())+3,m[1]]+=1
        require(set(hits)==set(RULES) and sum(hits.values())==12,'未单列链接的数字条号有变')
        for k,count in hits.items():
            p,num = k
            data['unlinked'].append(dict(location(p-3),原印页与编号='%s/%s'%k,次数=str(count),辨认=RULES[k]))
    return refs


def headings(v, page, data):
    prior_toc = prior.readrows('contents.csv')
    real = prior.contents(v)
    headers = list(HEAD.finditer(v))
    require(len(headers)==len(prior_toc)==len(real)==74,'题名数')
    seq = [(str(i),str(p)) for i,lst in enumerate(TOC,213) for p in lst]
    for m,r,x,pair in zip(headers,prior_toc,real,seq):
        title,t = m.groups()
        require(r['标题目标']==t==x['标题目标'] and r['标题 TeX'] and
                prior.digest(r['标题 TeX'])==x['源码指纹'] and
                (x['目录原页'],x['原列页码'])==pair and x['实在页']==pair[1],'目录交核 '+t)
        note = '原目录作闭子预概形，正文作闭子概形。' if t=='heading:2:2.9' else ''
        data['heading_pairs'].append(dict(目录页=pair[0],原印起页=pair[1],目标=t,
            目录题名=r['标题 TeX'],正文题名=title,题名校记=note))
    require('1960 年 7 月 22 日收稿' in v,'目录末收稿日有变')


def supplements(v, refs, keys, bound, by_number, data):
    for j,(name,year,whence) in enumerate([
            ('C. CHEVALLEY','1951','148'),('P. JAFFARD','1960','121 139 140 182'),
            ('M. NAGATA','1955','120 140 140'),('M. NAGATA','1958','99 105')],23):
        target = 'ref:II:'+str(j)
        alias = 'bib:ii:26' if j==26 else ''
        line = [s for s in v.splitlines() if r'\hypertarget{'+target+'}{}' in s]
        require(len(line)==1 and name in line[0] and year in line[0] and keys[target]==1,
                '书目续篇第 '+str(j)+' 条')
        if alias:
            require(keys[alias]==1 and r'\hypertarget{'+alias+'}{}' in line[0],'书目别名 '+alias)
        pp = ' '.join(str(n+3)for t in (target,alias)for n,s in refs.get(t,[]))
        require(pp==whence,'书目引处 '+target+' '+pp)
        data['bibliography'].append(dict(location(202),文献号=str(j),作者=name,年份=year,目标=target,
            别名=alias,引用原印页=pp,源码指纹=digest(line[0])))
    old = prior.readrows('errata.csv')
    require(len(old)==len(CORR)==24,'后出勘误数')
    for j,(row,(num,p,line)) in enumerate(zip(old,CORR)):
        t = row['作者勘误目标']
        expected = 'errata:II:4.2.7' if j==1 else 'err2a:ii:'+num if j<9 else (
            'errIII:'+str(j+5) if j<17 else 'err3a:ii:'+num)
        page = '218' if j<9 else '220' if j<13 else '220–221' if j==13 else '221' if j<17 else '345'
        source = 'EGAIII.2.pdf' if j<17 else 'EGAIV.4.pdf'
        legacy = '4.6.13.1' if j==13 else num
        require(num in by_number and row['第二章条号']==legacy and row['第二卷原印页']==str(p)
                and t==expected and row['原印页']==page and row['勘误原件']==source,'勘误定位 '+num)
        if not bound:
            continue
        places = ' '.join(str(n+3)for n,_ in refs[t])
        want = {12:'75 211',13:'93',17:'58 58',23:'127 127'}.get(j,str(p))
        require(places==want,'核对回引 '+t+' '+places)
        detail = {11:'原勘误未列第二卷页号，依（1.7.12）补定位。',
                  12:'另在术语索引后有说明。',
                  13:'第 92 页第 7 行在引理（4.6.13.1）之前，论证属于（4.6.13）。增补附在第 93 页。',
                  14:'原勘误改假设，并说明原证明关于底的局部性论断有缺口。'}.get(j,'')
        data['corrigenda'].append(dict(勘误目标=t,原件=source,原件印页=page,清单=row['清单'],
              作者所指条号=num,条头原印页=by_number[num]['原印页'],订正处原印页=str(p),
              原列行次=line,旧表条号=legacy,译文回引原印页=places,校记=detail))


def audit(book):
    v = clean(prior.volume(book))
    require(not re.search(r'\\(?:includegraphics|pdfximage|input|include|includepdf)\b',v),'出现外置图像或文件')
    before = r'\src{5}' in v
    bound = '% BEGIN text/ch3_01_05.tex' in book
    keys,labels = targets(book,bound,v)
    data = {name:[] for name in TABLES}
    marks = list(PAGE.finditer(v))
    require([m[1] for m in marks]==NAMES and all(keys[t]==1 for t in NAMES),'原页定位重缺或次序有变')
    cuts = [m.start() for m in marks]
    def page(pos):
        return max(1,bisect_right(cuts,pos))
    chunks = [v[m.end():z] for m,z in zip(marks,cuts[1:]+[len(v)])]
    chunks[0] = v[:cuts[0]]+chunks[0]
    pos,by_number = entries(v,page,keys,data)
    notes(v,page,pos,data)
    refs = links(v,page,keys,labels,bound,before,data)
    headings(v,page,data)
    supplements(v,refs,keys,bound,by_number,data)
    sources = prior.readrows('pages.csv')
    pages,eq,fig = prior.register(v)
    require(len(sources)==len(pages)==219 and len(eq)==299 and len(fig)==86,'原件、式或图总数有变')
    require(sum(int(x['连线数'])for x in fig)==339,'图连线数有变')
    require(len(prior.indices(v))==179 and len(prior.addenda(v))==35,'索引或清单一目标数')
    for row in eq:
        require(labels[row['标签']]==1,'公式标签重缺 '+row['标签'])
    counters = [Counter(x['文件页'] for x in data[k]) for k in ('items','annotations','blocks')]
    leaves = prior.readrows('footnotes.csv')
    for n,(src,entry,t,z) in enumerate(zip(sources,pages,NAMES,chunks),1):
        require(all(src[k]==v for k,v in entry.items()) and bool(src['复校记录']),'原件记录 '+t)
        numbers = [str(c[str(n)]) for c in counters]
        at = []
        for rows,k,title in ((eq,'公式号','本页带号式'),(fig,'图序','本页图序'),
                            (leaves,'原注序','原注序')):
            vals = [x[k] for x in rows if x['文件页']==str(n)]
            require('、'.join(vals)==src[title],'旧表页内汇总 '+t+' '+title+' '+repr(vals))
            at.append(str(len(vals)))
        data['page_details'].append(dict(location(n),页标=t,旧表范围=src['范围'],
            回引数=str(len(refs.get(t,[]))),条数=numbers[0],脚注数=numbers[1],
            另段题签数=numbers[2],带号式数=at[0],图数=at[1],初印原注数=at[2],
            无号行间式起数=str(sum(r'\tag{' not in m[0]for m in DISPLAY.finditer(z))),
            行内定界符数=str(z.count('$')),源码指纹=digest(z)))
    return data,bound,before


def baseline(name,bound,before):
    if not bound and name in ('unlinked','corrigenda'):
        return []
    expected = prior.readrows(name+'.csv')
    if before:
        updates = {r['标识']:r for r in prior.readrows('before992.csv') if r['表']==name}
        keep = []
        for r in expected:
            k = r[TABLES[name]]
            change = updates.pop(k,None)
            if change:
                if change['旧版无此行']=='是':
                    continue
                for field in ('次数','引用所在文件页','引文指纹','回引数','另段题签数','行内定界符数','源码指纹'):
                    if field in r:
                        r[field] = change[field]
            keep.append(r)
        require(not updates,'历史行无法定位 '+name)
        expected = keep
    if not bound and name=='references':
        expected = [r for r in expected if r['范围']=='本卷']
    return expected


def verify(path,strict=False,sources=None):
    data,bound,before = audit(prior.read(path))
    changes = []
    for name,rows in data.items():
        expected = baseline(name,bound,before)
        require(len(rows)==len(expected),(name,'行数有变',len(rows),len(expected)))
        for j,(actual,old) in enumerate(zip(rows,expected),2):
            for k,value in actual.items():
                if old.get(k)==value:
                    continue
                if k in ('引文指纹','源码指纹'):
                    changes.append((name,j))
                else:
                    raise ValueError((name,j,k,value,old.get(k)))
    if sources:
        for r in prior.readrows('sources.csv'):
            h = hashlib.sha256()
            with (sources/r['原件']).open('rb') as f:
                for chunk in iter(lambda:f.read(1<<20),b''):
                    h.update(chunk)
            require(h.hexdigest()==r['SHA256'],'原件指纹变化 '+r['原件'])
    if changes:
        print('请重看下列记录',changes)
        require(not strict,'严格模式下有未确认的内容改动')
    print('合订稿' if bound else '第二卷','R992 以前' if before else 'R992 逐页提示',
          '文件页 219，条头 559，页下注 415，题签',len(data['blocks']),
          '目录 74，初印原注 2，书目续篇 4，引文',sum(int(r['次数'])for r in data['references']))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description='核对第二卷条头、原页、注释、目录、书目及卷内外引文。')
    parser.add_argument('book',type=Path,help='第二卷或合订稿的主 TeX 文件')
    parser.add_argument('--sources',type=Path,help='原件目录')
    parser.add_argument('--strict',action='store_true',help='同步核对文本指纹')
    args = parser.parse_args()
    verify(args.book,args.strict,args.sources)
