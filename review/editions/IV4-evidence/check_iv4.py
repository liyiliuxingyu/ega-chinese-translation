"""Check the original-page inventory of EGA IV, Part IV."""
import re,hashlib,csv,argparse,bisect
from collections import Counter
from pathlib import Path
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def digest(s):return hashlib.sha256(re.sub(r'\s+','',s).encode('utf8')).hexdigest()
def require(ok,message):
    if not ok:raise ValueError(message)
def fascicle(s):
    a=s.index('% BEGIN section16-body.tex')
    b=s.index('% END B45.tex',a)
    return s[a:s.index(r'\endgroup',b)+len(r'\endgroup')]

def logical_text(v):
    # 仅在完整匹配以下排印上下文时还原四项版式处理。逐段校验仍按未分卷稿进行。
    possible=[
        (r'\Needspace{16\baselineskip}'+'\n'+r'\vspace{0pt minus 2pt}'+'\n'+r'\subsection{\texorpdfstring{$p$}{p} 次微分层与外微分}\label{toc:iv4:8}', '\n'+r'\vspace{0pt minus 2pt}', ''),
        (r'左侧竖直箭头来自\allowbreak 典范同态 $\PP^m_{X/S}(\F)\to\allowbreak\PP^n_{X/S}', r'\allowbreak ', ''),
        (r'\subsection[光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画]{光滑态射、非分歧态射与平展态射的\\局部刻画及无穷小刻画}\label{toc:iv4:29}',r'[光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画]{光滑态射、非分歧态射与平展态射的\\',r'{光滑态射、非分歧态射与平展态射的'),
        (r'\Needspace{10\baselineskip}'+'\n'+r'\Needspace{8\baselineskip}'+'\n'+r'\egap{18.8.8.1}', '\n'+r'\Needspace{8\baselineskip}', ''),
    ]
    for context,src,dst in possible:
        if context in v:
            require(v.count(context)==1 and context.count(src)==1,'排印处理的上下文必须唯一')
            v=v.replace(context,context.replace(src,dst))
    return v

def match_end(v,pos):
    depth=1
    while depth and pos<len(v):
        if v[pos-1]!='\\':depth+=(v[pos]=='{')-(v[pos]=='}')
        pos+=1
    require(depth==0,'括号未闭合')
    return pos
def register(v):
    pages=[];eq=[];fig=[];notes=[];articles=[];changes=[]
    mark=list(re.finditer(r'\\hypertarget\{((?:orig|leaf):IV4:((?:front)?\d+))\}',v))
    for i,m in enumerate(mark,1):
        leaf=i in (339,343)
        value='leaf:IV4:'+str(i) if leaf else 'orig:IV4:'+('front'+str(i) if i<=3 else str(i+1))
        require(m[1]==value,('页序或页标',i,m[1]))
        pages.append(dict(_pos=m.start(),原件='EGAIV.4.pdf',文件页=str(i),原印页='未印' if leaf or i<=3 else str(i+1),页标=m[1]))
    require(len(pages)==360,'页数应为 360')
    offsets=[m.start() for m in mark]
    def loc(i):
        j=bisect.bisect_right(offsets,i)
        require(0<j<=len(pages),('位置',i))
        u=pages[j-1]
        return dict(_pos=i,原件=u['原件'],文件页=u['文件页'],原印页=u['原印页'])
    stream=list(re.finditer(r'\\renewcommand\{\\newscope\}\{([^{}]+)\}|\\ega([ps])\{([\d.]+)\}|\\Corr\{(\d+)\}',v))
    scope='';items=[(-1,'')]
    for m in stream:
        if m[1]:scope=m[1];continue
        if m[4]:
            number=m[4]
            items.append((m.start(),'B '+number))
            changes.append(dict(loc(m.start()),序号=number,目标='err3b:'+number))
            continue
        pos=m.start()
        end=m.end()
        if m[2]=='s' and v[end]=='{':end=match_end(v,end+1)
        item=m[3]
        val=loc(end+len(adj[0])-1 if (adj:=re.match(r'\\hypertarget\{orig:IV4:\d+\}\{\}',v[end:])) else pos)
        val['_pos']=pos
        articles.append(dict(val,条号=item,类别=v[m.end()+1:end-1] if m[2]=='s' else '段',条目标='new:'+scope+':'+item))
        items.append((pos,item))
    item_pos=[x[0]for x in items]
    def item_at(i):return items[bisect.bisect_right(item_pos,i)-1][1]
    for m in re.finditer(r'\\(origfootnote|footnote)\{',v):
        whole=v[m.start():match_end(v,m.end())]
        level='原注' if m[1]=='origfootnote' or re.match(r'\\footnote\{(?:\\textbf\{)?原注',whole) else '作者后出勘误' if '作者后出勘误' in whole[:33] else '译者说明或引据'
        notes.append(dict(loc(m.start()),脚注序=str(len(notes)+1),类别=level,命令=m[1],源码指纹=digest(whole)))
    token=r'\\begin\{(equation\*?|align|tikzcd)\}[\s\S]*?\\end\{\1\}|(?<!\\)\\\[[\s\S]*?\\\]'
    for m in re.finditer(token,v):
        body=m[0];pos=m.start()
        tags=re.findall(r'\\tag\{([\d.]+|\$\*{1,2}_\{[^{}]+\}\$)\}\s*\\label\{(eq:[^{}]+)\}',body)
        require(len(tags)==body.count(r'\tag{'),('式签',body[:145]))
        pictures=list(re.finditer(r'\\begin\{tikzcd\}[\s\S]*?\\end\{tikzcd\}',body))
        if not tags and not pictures:continue
        require(not pictures or len(tags)<=1,body[:110])
        source='清单三 B' if int(loc(pos)['文件页'])>=344 else '第四章'
        section=item_at(pos)
        ids='、'.join(str(len(fig)+1+i)for i in range(len(pictures)))
        for pic in pictures:
            arrows=re.findall(r'\\arrow\[([dulr]+)(?:\]|,)',pic[0])
            require(len(arrows)==pic[0].count(r'\arrow'),pic[0])
            fig.append(dict(loc(pos+pic.start()),图序=str(len(fig)+1),出处=source,条号=section,兼列式号=tags[0][0]if tags else '',
                            连线数=str(len(arrows)),方向码=' '.join(arrows),源码指纹=digest(pic[0])))
        if not tags:continue
        if m[1]=='align':
            parts=re.split(r'\\\\(?:\[[^\]]+\])?',body[len(r'\begin{align}'):-len(r'\end{align}')])
        else:parts=[body]
        require(len(parts)==len(tags),body)
        for part,(tag,key)in zip(parts,tags):
            require(r'\tag{'+tag+'}' in part and r'\label{'+key+'}' in part,key)
            eq.append(dict(loc(pos+body.index(part)),出处=source,条号=section,式号=tag,标签=key,图序=ids,源码指纹=digest(part)))
    require(len(eq)==v.count(r'\tag{')==v.count(r'\label{eq:'),'带号式数目')
    require(len(fig)==v.count(r'\begin{tikzcd}'),'图数目')
    require(sum(int(row['连线数'])for row in fig)==v.count(r'\arrow'),'图中连线数目')
    return dict(pages=pages,equations=eq,diagrams=fig,footnotes=notes,paragraphs=articles,changes=changes)



def extract(v,register):
    bykey={row['条目标']:row['原印页'] for row in register['paragraphs']}
    count=Counter(row['条目标'] for row in register['paragraphs'])
    numbers=Counter()
    result=dict(书目=[],记号=[],术语=[],目录=[])
    pages=iter(register['pages']);printed='';reader=''
    for line in v.splitlines():
        if r'\hypertarget{orig:IV4:' in line or r'\hypertarget{leaf:IV4:' in line:
            for m in re.finditer(r'\\hypertarget\{((?:orig|leaf):IV4:[^{}]+)\}',line):
                loc=next(pages)
                if m[1]!=loc['页标']:raise ValueError(m[1])
                printed=loc['原印页'];reader=loc['文件页']
        if line.startswith((r'\egaidxrow{',r'\egatermrow{')):
            key='记号' if line.startswith(r'\egaidxrow{') else '术语'
            numbers[printed]+=1
            main,refs=line.split('}{\\IV',1)
            content=main.split('{',1)[1]
            items=re.findall(r'\\IV(?:term|idx)ref\{(\d+)\}\{([\d.]+)\}',r'\IV'+refs)
            if not items:raise ValueError(line)
            for i,(part,link) in enumerate(items,1):
                target='new:IV-'+part+':'+link
                if count[target]!=1:raise ValueError(target)
                result[key].append(dict(文件页=reader,原印页=printed,页内组次=str(numbers[printed]),
                                     组内次序=str(i),条目=content,原引=link,条目标=target,条首原印页=bykey[target],
                                     源码指纹=digest(line)))
        if line.startswith(r'\noindent\hypertarget{iv4:bib:'):
            idx=re.match(r'\\noindent\\hypertarget\{iv4:bib:(\d+)\}',line)[1]
            body=v[v.index(line):].split('\n\n',1)[0].split('% END',1)[0]
            result['书目'].append(dict(文件页=reader,原印页=printed,编号=idx,目标='iv4:bib:'+idx,源码指纹=digest(body)))
        if line.startswith(r'\egatocrow{'):
            m=re.fullmatch(r'\\egatocrow\{([^{}]*)\}\{\\hyperref\[(toc:iv4:\d+)\]\{(.*)\}\}\{\\hyperlink\{orig:IV4:(\d+)\}\{(\d+)\}\}',line)
            if not m or m[4]!=m[5]:raise ValueError(line)
            label=r'\label{'+m[2]+'}'
            if v.count(label)!=1 or v.count(r'\hypertarget{orig:IV4:'+m[4]+'}')!=1:raise ValueError(line)
            off=v.index(label);hd=v[:off].rsplit('\n',1)[-1]
            hd=hd[re.search(r'\\(?:ega|sub)?section',hd).start():]
            before=v[:off+len(label)]
            tail=v[off+len(label):]
            first=re.match(r'\s*(?:\\egap\{21\.3\.1\})?\\hypertarget\{orig:IV4:(\d+)\}',tail)
            pg=first[1] if first else re.findall(r'\\hypertarget\{orig:IV4:(\d+)\}',before)[-1]
            if m[2] in ['toc:iv4:80','toc:iv4:81']:
                pg=re.search(r'\\hypertarget\{orig:IV4:(\d+)\}',tail)[1]
            result['目录'].append(dict(文件页=reader,原印页=printed,编号=m[1],题目=m[3],原列页=m[4],
                                  题头页=pg,题目标=m[2],现稿题头=hd,源码指纹=digest(line)))
    return result


def sourcecheck(book,scope):
    count=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',book))
    labels=Counter(re.findall(r'\\label\{([^{}]+)\}',book))
    ent={0: '% BEGIN text/introduction.tex', 1: '% BEGIN text/ch0_08_13.tex', 2: '\\renewcommand{\\newscope}{0-IV}\n% BEGIN continuations/v28_ch0_14_15a.tex', 3: '% BEGIN text/ch1.tex', 4: '% BEGIN text/ch2.tex', 5: '% BEGIN text/ch3_01_05.tex', 6: '% BEGIN continuations/v28_iv1_intro_1_2.tex'}
    for j,start,end in [(0,0,2),(1,3,4),(2,4,5),(3,5,6)]:
        part=book[book.index(ent[start]):book.index(ent[end])]
        count.update('para:'+str(j)+':'+k for k in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',part))
    count.update('errata:I:'+k for k in re.findall(r'\\erritem\{([\d.]+)\}',book))
    count.update('errIII:'+k for k in re.findall(r'\\errIII\{(\d+)\}',book))
    groups=re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}',book)
    for name,part in zip(groups[1::2],groups[2::2]):
        count.update('new:'+name+':'+k for k in re.findall(r'\\ega[ps]\{([\d.]+)\}',part))
    outgoing=re.findall(r'\\hyperlink\{([^{}]+)\}',scope)
    tags=re.findall(r'\\hypertarget\{([^{}]+)\}',scope)
    refs=re.findall(r'\\hyperref\[([^\]]+)\]',scope)
    label=re.findall(r'\\label\{([^{}]+)\}',scope)
    bad=[(k,count[k])for k in sorted(set(outgoing+tags)) if count[k]!=1]+[(k,labels[k])for k in sorted(set(refs+label))if labels[k]!=1]
    for row in register(fascicle(book))['paragraphs']:
        key=row['条目标']
        require(count[key]==1,('条目标不唯一',key,count[key]))
    return dict(links=outgoing,refs=refs,targets=tags,labels=label,bad=bad)


# 只核所列八份线性化影印本的页树和关联对象，机器检查不代替核读印刷页。
OFFSET={'EGAI.pdf':1,'EGAII.pdf':3,'EGAIII.1.pdf':3,'EGAIII.2.pdf':1,'EGAIV.1.pdf':1,'EGAIV.2.pdf':3,'EGAIV.3.pdf':1,'EGAIV.4.pdf':1}
N_PAGES=dict(zip(OFFSET,(227,219,164,90,258,228,254,360)))
IV='EGAIV.4.pdf'

def scan_info(path, wanted):
    name=path.name
    raw=path.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    objects={}
    cursor=0
    while True:
        end=raw.find(b'\rendobj\r',cursor)
        if end<0:break
        start=raw.find(b' 0 obj\r',cursor,end)
        if start>=0:
            num=raw[raw.rfind(b'\r',cursor-1 if cursor else 0,start)+1:start].strip()
            if not num.isdigit():
                num=re.search(rb'(\d+)$',raw[max(0,start-16):start])[1]
            n=int(num)
            require(n not in objects,(name,'重复对象',n))
            objects[n]=(start+7,end)
        cursor=end+7
    def obj(n):
        a,b=objects[n]
        return raw[a:b]
    def header(n):
        a,b=objects[n];k=raw.find(b'\rstream',a,b)
        return raw[a:k if k>=0 else b]
    def ref(data,item):
        m=re.search(rb'/'+item+rb'\s+(\d+) 0 R',data)
        require(m is not None,(name,item))
        return int(m[1])
    catalog=[n for n in objects if b'/Type /Catalog' in header(n)]
    require(len(catalog)==1,(name,'目录树',catalog))
    seen=set()
    def descend(i):
        require(i not in seen,(name,'页树节点重复',i));seen.add(i)
        h=header(i)
        if re.search(rb'/Type\s*/Page\b',h):
            return [i]
        require(b'/Type /Pages' in h,(name,i,'页树节点'))
        ids=[]
        for j in re.findall(rb'(\d+) 0 R',re.search(rb'/Kids\s*\[([^\]]*)\]',h)[1]):
            k=int(j)
            require(ref(header(k),b'Parent')==i,(name,k,'父节点'))
            ids.extend(descend(k))
        require(len(ids)==int(re.search(rb'/Count\s+(\d+)',h)[1]),(name,i,'节点页数'))
        return ids
    pages=descend(ref(header(catalog[0]),b'Pages'))
    require(len(pages)==N_PAGES[name] and len(set(pages))==len(pages),(name,len(pages)))
    out=[]
    for leaf in sorted(wanted):
        require(1<=leaf<=len(pages),(name,'原件文件页越界',leaf))
        ident=pages[leaf-1]
        data=header(ident)
        content=ref(data,b'Contents');resources=ref(data,b'Resources')
        related={ident,content}
        def add_xobjects(n):
            if n in related:return
            related.add(n)
            for block in re.findall(rb'/XObject\s*<<(.*?)>>',header(n),re.S):
                for index in re.findall(rb'(\d+) 0 R',block):
                    add_xobjects(int(index))
        add_xobjects(resources)
        h=hashlib.sha256()
        for k in sorted(related):
            h.update(str(k).encode('ascii')+b'\0'+obj(k)+b'\0')
        out.append(dict(原件=name,文件页=str(leaf),原印页=printed_at(name,leaf),页对象=str(ident),
                        关联对象='、'.join(map(str,sorted(related))),页对象指纹=h.hexdigest()))
    src=dict(原件=name,文件总页数=str(len(pages)),核对文件页数=str(len(wanted)),SHA256=sha)
    return src,out

def printed_at(name,leaf):
    return '未印' if name==IV and leaf in (1,2,3,339,343) else str(leaf+OFFSET[name])

def scan_inventory(directory,requested):
    sources=[];scans=[]
    require(set(requested)==set(OFFSET),'原件种类')
    for name in OFFSET:
        src,rows=scan_info(directory/name,requested[name])
        sources.append(src);scans.extend(rows)
    return sources,scans



# 单独抽查的题头、重号、插入位置与初印位置。
EXTRA_DIAGRAMS = {17,18,21,30,44,46,47,48,49,50,52,53,55}
B53 = {'21.4.9':358, '21.4.10':360, '21.4.11':360, '21.4.12':361, '21.4.13':361}

def registered_page(p):
    return {k:p[k] for k in ('原件','文件页','原印页','页标')}

def within(v, rows, key):
    # Return the text following a numbered item up to the next one.
    i=next(i for i,r in enumerate(rows) if r['条目标']==key)
    a=rows[i]['_pos']
    b=rows[i+1]['_pos'] if i+1<len(rows) else v.index(r'\hypertarget{orig:IV4:333}')
    return a, v[a:b]

def addenda(v, locate):
    marked=re.findall(r'\\hypertarget\{orig:IV4:(\d+)\}\{\}\\OrigPage\{(\d+)\}',v)
    require(marked==[(str(i),str(i)) for i in range(345,362)] and v.count(r'\OrigPage{')==17,'清单标页')
    # The A markers can precede or follow the title. B numbers are printed.
    lines=list(re.finditer(r'(?m)^.*?\\(?:Typo\{|Corr\{(\d+)\}\{)',v))
    result=[]
    for j,m in enumerate(lines):
        group,num=('A',str(j+1)) if j<65 else ('B',str(j-64))
        require(m[1]==(num if group=='B' else None),('清单顺序',group,num))
        end=match_end(v,m.end())
        title=v[m.end():end-1]
        targets=re.findall(r'\\hypertarget\{([^{}]+)\}\{\}',v[m.start():v.index('\n',end)])
        require(len(targets)==1 and (group=='A' or targets==['err3b:'+num]),('清单目标',group,num,targets))
        a=m.start()
        b=lines[j+1].start() if j+1<len(lines) else v.index(r'\rule{.88\linewidth}',a)
        if j==64:b=v.index(r'\subsection*{B）正文的修改}',a)
        # The page mark standing directly before the NEXT correction belongs to it.
        segment=re.sub(r'(?:\\noindent)?\\hypertarget\{orig:IV4:\d+\}\{\}\\OrigPage\{\d+\}\s*$','',v[a:b])
        first,last=locate(a),locate(a+len(segment.rstrip())-1)
        result.append(dict(清单=group,顺次=num,题头=title,目标=targets[0],起始页标=first['页标'],末页标=last['页标'],
                           起始文件页=first['文件页'],末文件页=last['文件页'],起始原印页=first['原印页'],
                           末原印页=last['原印页'],源码指纹=digest(segment)))
    require(len(result)==118 and len(set(r['目标'] for r in result))==118,'清单目标数')
    require(Counter(r['起始原印页']for r in result[:65])=={'345':26,'346':33,'347':6},'清单 A 分页')
    spans={int(r['顺次']):(int(r['起始原印页']),int(r['末原印页'])) for r in result if r['末原印页']!=r['起始原印页']}
    expected={17:(348,349),19:(349,350),22:(350,351),30:(352,353),31:(353,355),
              32:(355,356),34:(356,357),44:(357,358),53:(358,361)}
    require(spans==expected,('清单跨页边界',spans))
    return result

def rebuild(v):
    r=register(v)
    pp=r['pages']
    cuts=[row['_pos'] for row in pp]+[len(v)]
    def locate(pos):
        i=bisect.bisect_right(cuts,pos)
        require(0<i<=360,('页范围',pos))
        return registered_page(pp[i-1])
    for j,row in enumerate(pp):
        row['源码指纹']=digest(v[cuts[j] if j else 0:cuts[j+1]])
        require(v.startswith(r'\hypertarget{'+row['页标']+'}{}',cuts[j]),('页标空参',j+1))
        require(row['原印页']==printed_at(IV,j+1),('印页',j+1))
    for i in [339,343]:
        require(r'\hypertarget{leaf:IV4:'+str(i)+r'}{}底本文件第 '+str(i)+' 页为空白，无印码。' in v,('空白页',i))
    rows=r['paragraphs']
    require(len(rows)==739 and len({a['条目标']for a in rows})==739,'正文条目')
    require([a['条目标']for a in rows if a['条号']=='21.10.13']==
            ['new:IV-21:21.10.13','new:IV-21-prop:21.10.13'],'同号两条')
    require([(a['类别'],a['原印页'])for a in rows if a['条号']=='21.10.13']==[('引理','294'),('命题','295')],'同号两条出处')
    f53=v.index(r'\Corr{53}{')
    for j,article in enumerate(rows):
        code=article['条号']
        p=article['原印页']
        source='第四章'
        if code in B53:
            key=r'\textbf{'+article['类别']+r'（\hyperlink{'+article['条目标']+'}{'+code+'}）}'
            require(p=='267' and v.count(key)==1 and v.index(key)>f53,('B53 插入条',code))
            p=locate(v.index(key))['原印页']
            require(int(p)==B53[code],('B53 出处',code,p))
            source='清单三 B53'
        article.update(出处=source,出处原印页=p,出处文件页=str(int(p)-1),出处页标='orig:IV4:'+p)
    require(sum(a['出处']=='清单三 B53'for a in rows)==5,'B53 五条')
    for fig in r['diagrams']:
        fig['译者题注']=''
        if int(fig['图序']) in EXTRA_DIAGRAMS:
            fig['出处']='译者补图'
            stop=fig['_pos']
            origin=v.rfind('译者',stop-1100,stop)
            require(origin>=0,('补图题注',fig['图序']))
            fig['译者题注']=v[origin:v.index('}',origin)]
            require(0<len(fig['译者题注'])<24 and '。' in fig['译者题注'],'补图题注范围')
    require(Counter(a['出处']for a in r['diagrams'])=={'第四章':66,'清单三 B':2,'译者补图':13},'图出处')
    require(sum(int(a['连线数'])for a in r['diagrams'])==458,'箭头')
    eq=r['equations']
    require(Counter(a['出处']for a in eq)=={'第四章':329,'清单三 B':5},'式出处')
    require([e['式号']for e in eq if '*'in e['式号']]==['$*_{d}$','$*_{d+1}$','$**_{d+1,h}$'],'星号式')
    require([e['标签']for e in eq if e['式号']=='17.13.9.1']==['eq:IV:17.13.9.1','eq:IV:17.13.9.1:seq'],'重号式')
    require([e['式号']for e in eq if e['式号'].startswith('21.6.6.')] == ['21.6.6.2'],'未印式号')
    require(sum(e['式号']=='21.12.4' for e in eq)==1 and
            sum(f['兼列式号']=='21.6.12.2' for f in r['diagrams'])==2,'三层式号和合列图')
    require(Counter(a['类别']for a in r['footnotes'])=={'原注':11,'作者后出勘误':3,'译者说明或引据':17},'脚注身份')
    r['addenda']=addenda(v,locate)
    for ch,ad in zip(r.pop('changes'),r['addenda'][65:],strict=True):
        require((ch['目标'],ch['序号'],ch['原印页'])==(ad['目标'],ad['顺次'],ad['起始原印页']),ch)
    r['transnotes']=[]
    for i,m in enumerate(re.finditer(r'\\transnote\{',v),1):
        body=v[m.start():match_end(v,m.end())]
        r['transnotes'].append(dict(locate(m.start()),译注序=str(i),源码指纹=digest(body)))
    require(len(r['transnotes'])==764,'译注')
    r['display']=[]
    pattern=r'(?<!\\)\\\[[\s\S]*?\\\]|\\begin\{(align\*|equation\*)\}[\s\S]*?\\end\{\1\}'
    for m in re.finditer(pattern,v):
        if r'\tag{' in m[0]:
            require(any(a['_pos']==m.start() for a in eq),('另标式号',m[0][:60]))
            continue
        i=len(r['display'])+1
        ids='、'.join(a['图序']for a in r['diagrams'] if m.start()<=a['_pos']<m.end())
        r['display'].append(dict(locate(m.start()),陈列序=str(i),环境=m[1]or r'\[',图序=ids,源码指纹=digest(m[0])))
    require(Counter(e['环境'] for e in r['display'])=={r'\[':1014,'align*':3},'无号陈列数')
    r['artwork']=[]
    for i,m in enumerate(re.finditer(r'\\begin\{tikzpicture\}[\s\S]*?\\end\{tikzpicture\}',v),1):
        if i>1:require(r'\newcommand{\sgTangent}' in v[m.start()-80:m.start()],('切层记号',i))
        r['artwork'].append(dict(locate(m.start()),序号=str(i),用途='题名页徽记' if i==1 else '切层字形定义',源码指纹=digest(m[0])))
    require(len(r['artwork'])==3 and r['artwork'][1]['源码指纹']==r['artwork'][2]['源码指纹'],'非交换图绘制')
    idx=extract(v,r)
    for a,b in zip(['书目','记号','术语','目录'],['bibliography','notation','terms','contents']):
        r[b]=idx[a]
    check_structure(v,r,locate)
    return r



# 以条首与实际所据语句分栏。若同组牵涉多处，依次列出有关各条。
SUPPORT={
    ('334','14','1'):('16.7.1、16.7.2','37'),
    ('334','37','1'):('20.1.1、20.1.2','226、227'),
    ('335','19','1'):('21.1.2','256'),
    ('335','43','1'):('21.7.1、21.7.3','277、278'),
    ('335','44','2'):('21.10.11、21.10.12','293、294'),
    ('336','6','1'):('18.10.10','161'),
    ('337','9','1'):('20.1.1、20.1.2','226、227'),
    ('337','16','1'):('20.1.3','227'),
    ('338','4','2'):('21.10.11、21.10.12','293、294'),
    ('339','26','1'):('19.2.1','190'),
}
def idxkey(a):
    return tuple(a[k] for k in ['原印页','页内组次','组内次序'])
def support(row,pages):
    return SUPPORT.get(idxkey(row),(row['原引'],pages))
def lookup_article(t):
    return 'new:IV-'+t.split('.')[0]+':'+t

def check_structure(v,r,locate):
    toc=r['contents']
    require([row['题目标'] for row in toc]==['toc:iv4:'+str(i) for i in range(1,82)],'目录顺序')
    require(Counter(row['原印页']for row in toc)=={'341':27,'342':31,'343':23},'目录分页')
    miss=[(i,t['原列页'],t['题头页'])for i,t in enumerate(toc,1)if t['原列页']!=t['题头页']]
    require(miss==[(19,'65','63'),(55,'223','225'),(56,'223','225'),(57,'224','226')],('目录异页',miss))
    require('由 P. Gabriel 撰写。' in toc[9]['现稿题头'] and r'\origfootnote{' in toc[9]['现稿题头'] and
            r'\hyperlink{iv4:bib:42}{[42]}' in toc[9]['现稿题头'],'16.8 题注')
    require(toc[69]['现稿题头']==r'\subsection{用子预概形解释余维1的正循环}','21.7 题头')
    require('正则环' in toc[73]['题目'] and '正则局部环' in toc[73]['现稿题头'],'21.11 题头')
    require(toc[76]['现稿题头']==r'\subsection{Ramanujam--Samuel 定理}','21.14 题头')
    tail=v[v.rindex(r'\egatocrow{'):v.index(r'\hypertarget{leaf:IV4:343}')]
    refs=re.findall(r'\\(?:hyperlink\{orig:IV4:(\d+)\}|hyperref\[toc:iv4:(\d+)\])',tail)
    require([(p or '题'+q) for p,q in refs[-10:]]==
            ['题19','65','63','题55','题56','223','225','题57','224','226'],'目录校记的双向定位')
    require([(q['原印页'],q['编号']) for q in r['bibliography']]==[('333',str(n)) for n in range(41,45)],'书目条号')
    for kind,expected,groups in [('notation',{'334':45,'335':55},96),('terms',{'336':44,'337':53,'338':52,'339':32},180)]:
        rows=r[kind]
        require(Counter(x['原印页']for x in rows)==expected,(kind,'条数'))
        require(len({idxkey(x)[:2]for x in rows})==groups,(kind,'组数'))
        require(len(set(idxkey(x)for x in rows))==len(rows),(kind,'组内次序'))
    require(len(re.findall(r'\\IV(?:idx|term)ref\{\d+\}\{[\d.]+\}',v))==324,'索引及校记条引')
    div=[a for a in r['notation'] if a['原引']=='21.2.1']
    require(len(div)==1 and idxkey(div[0])==('335','19','1') and
            div[0]['条首原印页']=='258' and r'\operatorname{Div}(A)' in div[0]['条目'],'记号 Div(A)')
    ideals=[a for a in r['terms'] if a['原引']=='21.2.1']
    require([(a['条目'],a['条首原印页'])for a in ideals]==[('分式理想','258'),('可逆分式理想','258')],'术语 21.2.1')
    items=r['paragraphs']
    n,s=within(v,items,'new:IV-21:21.1.2')
    pos=s.index(r'\operatorname{Div}(A)$ 代替 $\operatorname{Div}(\Spec(A))')
    require(locate(n)['原印页']=='255' and locate(n+pos)['原印页']=='256','Div(A) 定义所在页')
    n,s=within(v,items,'new:IV-21:21.2.1')
    for x in ideals:
        pos=s.index(r'\emph{'+x['条目']+'}')
        require(locate(n+pos)['原印页']=='258','分式理想及可逆分式理想的定义')
    for num,word,printed in [('18.10.10','上非分歧','161'), ('19.2.1','横截正则','190'),('20.1.3','亚纯函数','227')]:
        n,s=within(v,items,lookup_article(num))
        require(locate(n+s.index(word))['原印页']==printed,('索引参见',num))

def portable(rows):
    return [{k:v for k,v in row.items() if not k.startswith('_')} for row in rows]

def links(book,v):
    clean=re.sub(r'\\hyperlink\{new:IV-#1:#2\}\{#2\}',r'#2',v)
    clean=re.sub(r'\\IV(?:idx|term)ref\{(\d+)\}\{([\d.]+)\}',r'\\hyperlink{new:IV-\1:\2}{\2}',clean)
    clean=re.sub(r'\\ref\{([^{}]+)\}',r'\\hyperref[\1]{}',clean)
    report=sourcecheck(book,clean)
    require(not report['bad'],('合订源码目标不唯一或缺失',report['bad'][:10]))
    require([len(report[k])for k in ['links','refs','targets','labels']]==[4980,666,500,415],'合订源码链接计数')
    return report

def check_basis(table,now):
    items=now['paragraphs']
    stops=[a['原印页']for a in items[1:]]+['332']
    bounds={a['条目标']:(int(a['原印页']),int(stop)) for a,stop in zip(items,stops)}
    seen=set()
    for kind in ['notation','terms']:
        for row in table[kind]:
            key=idxkey(row)
            basis=(row['依据条'],row['依据原印页'])
            require(basis==support(row,row['依据原印页']),('索引依据',kind,key))
            labels=[lookup_article(t) for t in basis[0].split('、')]
            require(row['依据目标']=='、'.join(labels),('依据目标',kind,key))
            for p in basis[1].split('、'):
                require(any(bounds[target][0]<=int(p)<=bounds[target][1] for target in labels),('索引依据越界',basis,key,p))
            if row['原引']=='21.2.1' and kind=='terms':
                require(basis==('21.2.1','258'),'术语分式理想')
            if kind=='terms':require(bool(row['原词']),('原词空缺',key))
            seen.add(key)
    require(SUPPORT.keys()<=seen,'索引特殊条项不全')
    for k in ('equations','diagrams','footnotes'):
        for a in table[k]:
            pos=a['原件纵向位置']
            require(bool(a['核对内容']),('缺少核对内容',k,a))
            if a.get('出处')=='译者补图':
                require(pos=='补图无原位' and '译者' in a['核对内容'],a)
            elif a.get('类别')=='译者说明或引据':require(pos=='参见校记',a)
            else:require(pos.endswith('%') and 0<float(pos[:-1])<100,('原件纵向位置',k,pos))



def crossrows(table,now):
    items={(a['清单'],a['顺次']):a for a in now['addenda']}
    scans={(s['原件'],s['文件页']):s for s in table['scans']}
    require(len(scans)==len(table['scans'])==503,'原件关联页数')
    requested={k:set()for k in OFFSET}
    for page in now['pages']:
        k=(page['原件'],page['文件页'])
        require(scans[k]['原印页']==page['原印页'],('本册文件页',k))
        listed=table['pages'][int(k[1])-1]
        require(listed['页对象指纹']==scans[k]['页对象指纹'],('本册原页指纹',k))
        for key,title,sub in [('equations','式号','本页式号'),('diagrams','图序','本页图序'),('footnotes','脚注序','本页脚注序')]:
            require(listed[sub]=='、'.join(r[title]for r in now[key] if r['文件页']==k[1]),(sub,k))
        requested[IV].add(int(k[1]))
    for row in table['contents']:
        for field,which in [('原列页','原列页标'),('题头页','题头页标')]:
            require(row[which]==now['pages'][int(row[field])-2]['页标'],('目录页标',field,row))
    count=Counter()
    chain=[]
    starts=[]
    identities=set()
    for x in table['cross']:
        k=x['清单'],x['顺次']
        it=items[k]
        count[k]+=1
        if count[k]==1:starts.append(k)
        require(str(count[k])==x['项内页序'],('项内顺序',k))
        require(x['目标']==it['目标'] and x['清单原印页']==it['起始原印页'] and
                x['清单末页']==it['末原印页'] and x['清单页标']==it['起始页标'],('勘误条目',k))
        f,p=x['所校原件'],x['所校文件页']
        require((k,f,p)not in identities,('所校页重复',k,f,p))
        identities.add((k,f,p))
        requested[f].add(int(p))
        scan=scans[f,p]
        require(scan['原印页']==x['所校原印页']==printed_at(f,int(p)) and x['所校页指纹']==scan['页对象指纹'],('所校原页',k,f,p))
        require(bool(x['所校内容']) and x['复校轮次']==table['addenda'][len(starts)-1]['复校轮次'],('所校说明',k))
        chain.append(k)
    require(starts==list(items) and len(chain)==178 and chain==[k for k in items for _ in range(count[k])],'清单 118 项对读顺次')
    require(count['B','53']==21 and (('B','53'),IV,'266') in identities,'B53 被增补处')
    require(all((('B','35'),'EGAIV.3.pdf',p) in identities for p in ('93','193')),'B35 原列页和实查页')
    require((('B','52'),IV,'252') in identities,'B52 实查页')
    seq={k:int(x['核对文件页数'])for k,x in zip(OFFSET,table['sources'],strict=True)}
    require([x['原件']for x in table['sources']]==list(OFFSET),'原件顺序')
    require({k:len(p)for k,p in requested.items()}==seq,'分册所查页数')
    require([(s['原件'],int(s['文件页']))for s in table['scans']]==
            [(k,p)for k in OFFSET for p in sorted(requested[k])],'原件清单所用页和页序')
    for s in table['scans']:
        require(s['原印页']==printed_at(s['原件'],int(s['文件页'])),'原件印页换算')
    return requested

def table_hash(path):
    # Ignore platform-specific line endings and UTF-8 BOM.
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def get_table(folder,file):
    path=folder/file
    require(table_hash(path)==HASHES[file],('登记文件内容有变',file))
    with path.open(encoding='utf-8-sig',newline='') as h:
        result=list(csv.DictReader(h))
    require(all(None not in a and None not in a.values() for a in result),('表格字段',file))
    return result

def run(path,strict=False,sources=None):
    folder=Path(__file__).resolve().parent
    table={Path(name).stem:get_table(folder,name) for name in HASHES}
    book=read(path)
    v=logical_text(fascicle(book))
    now=rebuild(v)
    changes=[]
    for k,rows in now.items():
        require(len(table[k])==len(rows),(k,'数目不符',len(rows),len(table[k])))
        for j,(old,fresh) in enumerate(zip(table[k],portable(rows),strict=True),1):
            for field,value in fresh.items():
                if field=='源码指纹' and old[field]!=value:
                    changes.append((k,j,old.get('原印页')or old.get('起始原印页')))
                else:
                    require(old[field]==value,(k,j,field,old[field],value))
    check_basis(table,now)
    req=crossrows(table,now)
    print('原页 360，编号正文 739，式号 334，无号陈列 1017，交换图 81，箭头 458。')
    print('脚注 31，另有译注 764。目录 81，书目 4，记号 100 引，术语 181 引，清单三 118 项及所校原页 178 条。')
    if changes:
        print('源码指纹有变，请复核',len(changes),'处。前十处为',changes[:10])
        require(not strict,'严格核验未通过')
    elif strict:print('源码指纹一致。')
    report=links(book,v)
    print('合订稿中本册普通链接',len(report['links']),'处，标签引用',len(report['refs']),'处。目标均唯一。')
    if sources:
        src,pages=scan_inventory(Path(sources),req)
        for k,actual in [('sources',src),('scans',pages)]:
            expected=table[k]
            require(len(actual)==len(expected),(k,'原件记录数'))
            for a,b in zip(actual,expected):
                require(a==b,('原件或页对象有变',k,a['原件'],a.get('文件页')))
        print('8 份原件、503 个不同文件页的页树、对象和指纹一致。')
    else:
        print('本次未指定原件目录，未读取原件 PDF。')

def main():
    p=argparse.ArgumentParser(description='第四章第四分册源码、原页登记与所用原扫核验')
    p.add_argument('book',type=Path,help='完整合订稿的 TeX 文件')
    p.add_argument('--strict',action='store_true',help='源码片段指纹改变也判为失败')
    p.add_argument('--sources',type=Path,help='所用 8 份 PDF 原件所在目录')
    opts=p.parse_args()
    run(opts.book,opts.strict,opts.sources)



HASHES={
    "pages.csv": "130008a9a749fbda09ba21344f126b51ed3fa2f7fe9fe467dc310fd81a4ec651",
    "equations.csv": "b8be2ee1fe07e3d2714f00d8c8096c55d6a48410422512163a76959556d68d1b",
    "diagrams.csv": "6bc86e4e07602e8117a2bcfbe507e8b20d85a7be05e18a4c8c7648c684d6e710",
    "footnotes.csv": "8dcb2ccf84c0183661735bad6a57f5035c9aba0135d9092936131c29062be7e4",
    "paragraphs.csv": "760531b4370a22722e153f2644aa719bf93cd12e4bc08be072e63356ccb42bb8",
    "addenda.csv": "d47d1f7b85aac7f9d0703cfc18a5ffb04711f2fc4dc7a6108e7b793b1e0bd1ab",
    "transnotes.csv": "b11a014d4ace944fb8bdfb7ce46b12602e1431ee15bd296e891b534f8c274f07",
    "display.csv": "5d172971b1a903e3ed26e1822ea90cd568f3c4b48f05fbdc9ff1859e0315cddb",
    "artwork.csv": "cf533aed1f66b434917e0b7c3da4ca5e16b7b2e64d15994d8a0b4c48393b4907",
    "bibliography.csv": "b2cf7c676021c1aa8e9ced561247291525a118cd1ab0e38baaff4ad108d56694",
    "notation.csv": "2719742e84450bc8c28b63558a97adf0ac56b910f44dd1327acb0b972cbb892b",
    "terms.csv": "33d8da4129d72c85d636847e64fbf5ab86b9183965923070bf9ba15d84426c14",
    "contents.csv": "5ea232e3981792ea5c018346b33c1642bd002b5be52b1298c7934398c073ed52",
    "sources.csv": "f2bbe04e0926c17abb54af465b44f6d9c4081967cdcfa36573735ca31d326fa2",
    "scans.csv": "7463cef1b95dad6d9eba6b92919ecd62d46a07a779e0c8988a3755435936eede",
    "cross.csv": "d80d65df6b7176c22234927315c5e3e00c3c56f67fd15e014733bcc48df7dba0"
}

if __name__=="__main__":
    main()
