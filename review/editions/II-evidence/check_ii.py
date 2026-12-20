"""Read-only structural check for EGA II, including the original appendix."""
import argparse,csv,hashlib,re
from pathlib import Path
from collections import Counter
folder=Path(__file__).resolve().parent
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def digest(s):return hashlib.sha256(re.sub(r'\s+','',s).encode('utf8')).hexdigest()
def readrows(f):
    with (folder/f).open(encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
def piece(s,name):
    start='% BEGIN '+name+'.tex'
    end='% END '+name+'.tex'
    if s.count(start)!=1 or s.count(end)!=1:raise ValueError('找不到唯一的篇首与篇末 '+name)
    return s.split(start)[1].split(end)[0]
def volume(s):
    return piece(s,'text/ch2')+'\n'+piece(s,'backmatter/volume_II')
def require(ok,issue):
    if not ok:raise ValueError(issue)
def register(v):
    """Parse whole equations, individual rows of align and the corresponding diagram environments."""
    pages=[];fig=[];eq=[];loc=None;item=None
    for m in re.finditer(r'\\hypertarget\{(?P<type>orig|leaf):II:(?P<page>\d+)\}'
            r'|\\ega(?:statement|par)\{(?P<item>[\d.]+)\}|\\erritem\{(?P<err>[\d.]+)\}'
            r'|\\begin\{(?P<env>tikzcd|equation|align)\}[\s\S]*?\\end\{(?P=env)\}',v):
        if m['page']:
            n=int(m['page']);blank=m['type']=='leaf'
            loc={'原件':'EGAII.pdf','文件页':str(n if blank else n-3),'原印页':'未印' if blank else str(n)}
            pages.append(dict(loc,页标=m['type']+':II:'+str(n)))
            continue
        if m['item'] or m['err']:
            item=m['item'] or m['err']
            continue
        require(loc is not None,'页标缺失')
        body=m[0]
        require(r'\hypertarget{orig:II:' not in body,'检查公式内跨页')
        source='清单一' if int(loc['文件页'])>=214 else '第二章'
        tags=re.findall(r'\\tag\{([^{}]+)\}\s*\\label\{([^{}]+)\}',body)
        pictures=re.findall(r'\\begin\{tikzcd\}[\s\S]*?\\end\{tikzcd\}',body)
        require(not pictures or len(tags)<=1,'需复看带多图的公式')
        figure_ids='、'.join(str(1+len(fig)+i) for i in range(len(pictures)))
        for diagram in pictures:
            arrows=re.findall(r'\\arrow\[([udrl]+)(?:,|\])',diagram)
            require(len(arrows)==diagram.count(r'\arrow'),diagram)
            fig.append(dict(loc,图序=str(len(fig)+1),来源=source,条号=item or '',兼列公式号=tags[0][0] if tags else '',
                    环境='tikzcd',连线数=str(len(arrows)),方向码=' '.join(arrows),源码指纹=digest(diagram)))
        if m['env']=='tikzcd':continue
        lines=re.split(r'\\\\(?:\[[^\]]*\])?',body[m.end('env')-m.start()+1:body.rfind(r'\end{align}')]) if m['env']=='align' else [body]
        require(len(tags)==len(lines) and len(tags)>0,body)
        for (tag,label),line in zip(tags,lines):
            require(r'\tag{'+tag+'}' in line and r'\label{'+label+'}' in line,line)
            star=tag==r'$\ast$'
            key='eq:2:5.2.1:star' if star else ('eq:errata:I:' if source=='清单一' else 'eq:2:')+tag
            require(label==key,'公式号及标签不合 '+label)
            eq.append(dict(loc,来源=source,公式号='∗' if star else tag,标签=label,图序=figure_ids,源码指纹=digest(line)))
    require(len(fig)==v.count(r'\begin{tikzcd}') and r'\begin{tikzpicture}' not in v,'有未计图')
    require(len(eq)==v.count(r'\tag{'),'有未计公式号')
    return pages,eq,fig
def contents(v):
    toc=v[v.index(r'\hypertarget{orig:II:213}'):v.index(r'\hypertarget{leaf:II:213}')]
    rows=[];page='213'
    for line in toc.splitlines():
        hit=re.search(r'\\hypertarget\{orig:II:(\d+)\}\{\}',line)
        if hit:page=hit[1]
        match=re.search(r'\\hyperlink\{((?:heading:2:|back:II:)[^{}]+)\}\{(.*)\}\s*&\\hyperlink\{orig:II:(\d+)\}\{(\d+)\}',line)
        if not match:continue
        heading,name,target,printed=match.groups()
        require(printed==target,'目录页码 '+line)
        val=r'\hypertarget{'+heading+'}{}'
        require(v.count(val)==1 and v.count(r'\hypertarget{orig:II:'+target+'}{}')==1,heading)
        headpos=v.index(val)
        selected=re.findall(r'\\hypertarget\{orig:II:(\d+)\}',v[:headpos])
        nextpage=re.match(r'\s*(?:\\hypertarget\{leaf:II:\d+\}\{\}\s*)?\\hypertarget\{orig:II:(\d+)\}',v[headpos+len(val):])
        actual=nextpage[1] if nextpage else selected[-1]
        rows.append({'目录原页':page,'标题目标':heading,'原列页码':printed,'实在页':actual,'源码指纹':digest(name)})
    return rows
def identifiers(v):
    ch=v[:v.index(r'\hypertarget{leaf:II:201}')]
    items=re.findall(r'\\(?:egapar|egastatement|tag)\{(\d+\.\d+\.\d+\.\d+)\}',ch)
    require(len(items)==len(set(items)),'四层编号重复')
    for item in items:
        pref,k=item.rsplit('.',1)
        for i in range(1,int(k)):require(pref+'.'+str(i) in items,'四层编号缺项 '+item)
    return items
def locate(v,offset):
    seq=list(re.finditer(r'\\hypertarget\{orig:II:(\d+)\}',v[:offset]))
    require(seq,'定位原印页失败')
    pg=seq[-1][1]
    return {'原件':'EGAII.pdf','文件页':str(int(pg)-3),'原印页':pg}

def indices(v):
    dests=Counter(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',v))
    rows=[]
    for page,total in [(207,36),(208,38),(209,37),(210,43),(211,25)]:
        sect=re.split(r'\\hypertarget\{(?:leaf|orig):II:\d+\}',v.split(r'\hypertarget{orig:II:'+str(page)+'}{}')[1],maxsplit=1)[0]
        lines=[s.strip() for s in sect.splitlines() if '&' in s and s.strip().endswith(r'\\')]
        require(len(lines)==total,('索引项数',page,len(lines)))
        for j,line in enumerate(lines,1):
            left,right=line.rsplit('&',1)
            refs=re.findall(r'\\hyperlink\{para:2:([\d.]+)\}\{([\d.]+)\}',right)
            require(refs and all(t==s and dests[t]==1 for t,s in refs),('索引条引',page,j,right))
            left=re.sub(r'\\textsuperscript\{\d+\}','',left).strip()
            rows.append({'原件':'EGAII.pdf','文件页':str(page-3),'原印页':str(page),'页内序':str(j),
                         '原引条号':'、'.join(a for a,_ in refs),'中译 TeX':left,'源码指纹':digest(line)})
    return rows

def headers4(v):
    a=v[:v.index(r'\hypertarget{leaf:II:201}')]
    return [dict(locate(v,m.start()),正文条号=m[2],命令=m[1]) for m in re.finditer(
        r'\\(egapar|egastatement)\{(\d+\.\d+\.\d+\.\d+)\}',a)]

def footnotes(v):
    rows=[]
    for i,m in enumerate(re.finditer(r'\\origfootnote\{',v),1):
        j=m.end()
        level=1
        while level and j<len(v):
            if v[j-1]!='\\':level+=(v[j]=='{')-(v[j]=='}')
            j+=1
        require(level==0,'原注括号')
        rows.append(dict(locate(v,m.start()),原注序=str(i),源码指纹=digest(v[m.start():j])))
    return rows

def addenda(v):
    rows=[]
    for m in re.finditer(r'\\hypertarget\{errata:(0|I):([\d.]+)\}\{\}|\\erritem\{([\d.]+)\}',v):
        chapter=m[1] or 'I'
        item=m[2] or m[3]
        rows.append(dict(locate(v,m.start()),所属章=chapter,条号=item,链接='errata:'+chapter+':'+item))
    return rows

def verify_references(v,book,eq):
    direct=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',v))
    direct.update('para:2:'+n for n in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',v))
    direct.update('errata:I:'+n for n in re.findall(r'\\erritem\{([\d.]+)\}',v))
    for target in re.findall(r'\\hyperlink\{([^{}]+)\}',v):
        if target.startswith(('para:2:','leaf:II:','orig:II:','back:II:','heading:2:','errata:I:','ref:II:')):
            require(direct[target]==1,'第二卷内部目标 '+target)
    labels={q['标签']for q in eq}
    for target in re.findall(r'\\hyperref\[([^\]]+)\]',v):
        if target.startswith(('eq:2:','eq:errata:I:')):require(target in labels,'公式指引 '+target)
    if '% BEGIN text/ch3_01_05.tex' in book:
        for row in readrows('errata.csv'):
            key=row['作者勘误目标']
            require(r'\hyperlink{'+key+'}' in v,'未见第二卷勘误回引 '+key)
            command=r'\errIII{'+key[7:]+'}' if key.startswith('errIII:') else r'\hypertarget{'+key+'}'
            require(book.count(command)==1,'勘误目标不唯一 '+key)

def main():
    parser=argparse.ArgumentParser(description='核对第二卷原页、原目录、图式及公式。')
    parser.add_argument('book',type=Path)
    parser.add_argument('--sources',type=Path,help='原件所在目录')
    parser.add_argument('--strict',action='store_true',help='要求数学源码指纹一致')
    q=parser.parse_args();book=read(q.book);v=volume(book)
    pages,eq,fig=register(v);toc=contents(v);items=identifiers(v)
    require([int(r['文件页']) for r in pages]==list(range(1,220)),'原页不连续')
    require([r['文件页'] for r in pages if r['原印页']=='未印']==['1','201','203','209','213'],'未印页次')
    require(len(toc)==74 and len({q['标题目标'] for q in toc})==74,'原目录条目数')
    require(Counter(r['目录原页']for r in toc)=={'213':28,'214':34,'215':12},'原目录分界')
    require(all(r['实在页']==r['原列页码']for r in toc),'原页码与节题位置不符')
    idx=indices(v)
    headers=headers4(v)
    leaves=footnotes(v)
    changes=addenda(v)
    titlemarks=Counter(re.findall(r'\\hypertarget\{((?:orig|leaf):II:\d+|(?:back:II:|heading:2:)[^{}]+)\}',book))
    require(len(titlemarks)==219+len(toc) and set(titlemarks.values())=={1},'原页或题名重复')
    require(len(headers)==18 and len(leaves)==2 and len(changes)==35,'正文四层条号、原脚注或清单一的目标数')
    require(sum(int(z['连线数']) for z in fig)==339,'图中连线数')
    require(len([r for r in eq if r['来源']=='清单一'])==10,'清单一带号式')
    require(len([r for r in eq if r['公式号']=='∗'])==1,'星号')
    verify_references(v,book,eq)
    labels=Counter(re.findall(r'\\label\{([^{}]+)\}',book))
    require(all(labels[r['标签']]==1 for r in eq),'公式标签不唯一')
    require(len(eq)==299 and len(fig)==86 and len(items)==306,'公式、图、条号计数')
    differences=[]
    for filename,rows in (('pages.csv',pages),('equations.csv',eq),('diagrams.csv',fig),('contents.csv',toc),('notation.csv',idx[:74]),('terms.csv',idx[74:]),('paragraphs.csv',headers),('footnotes.csv',leaves),('addenda.csv',changes)):
        expected=readrows(filename)
        require(len(expected)==len(rows),filename+' 行数')
        for i,(actual,ref) in enumerate(zip(rows,expected),1):
            for k,z in actual.items():
                if ref[k]==z:continue
                if k=='源码指纹':differences.append((filename,i))
                else:raise ValueError((filename,i,k,ref[k],z))
    if differences:
        print('以下源码段有改动，需重看',differences)
        require(not q.strict,'源码指纹变化')
    if q.sources:
        for row in readrows('sources.csv'):
            src=q.sources/row['原件']
            require(hashlib.sha256(src.read_bytes()).hexdigest()==row['SHA256'],'原件不合 '+str(src))
    print('原页',len(pages),'目录标题',len(toc),'带号式',len(eq),'图',len(fig),'连线',sum(int(r['连线数'])for r in fig),'第二章四层编号',len(items),'索引',len(idx),'作者原注',len(leaves),'清单一目标',len(changes))
if __name__=='__main__':main()
