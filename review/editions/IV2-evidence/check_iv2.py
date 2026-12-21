"""从保留工程分段标记的合订稿或第四卷重检第二分册。仅需 Python 标准库。"""
import argparse
import bisect
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
TABLES = ('items', 'equations', 'diagrams', 'footnotes', 'headings', 'pages',
          'contents', 'indices', 'bibliography', 'errata', 'references')
PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):IV\.2:\d+)\}\{\}')
NAMES = ['leaf:IV.2:1'] + ['orig:IV.2:'+str(j) for j in range(5,232)]
ITEM = re.compile(r'\\ega[ps]\{([\d.]+)\}')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
HEAD = re.compile(r'(?m)^\\(?:sub)?section\{(.+?)\}\\hypertarget\{heading:IV:([\d.]+)\}\{\}')
DISP = re.compile(r'\\begin\{(equation|align)\}([\s\S]*?)\\end\{\1\}|(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]')
FIG = re.compile(r'\\begin\{tikzcd\}([\s\S]*?)\\end\{tikzcd\}')
NOTE = re.compile(r'\\(origfootnote|transnote|footnote|cmt)\{')
ADDED = {'3.1.10.2': 17, '3.1.10.3': 17, '3.1.10.4': 17, '3.1.10.5': 17,
         '3.2.9': 18, '4.2.1.4': 19, '4.2.1.5': 19, '4.5.19.3': 20,
         '6.2.4': 22, '6.2.4.1': 22}


def require(result, why):
    if not result:
        raise ValueError(why)


def read(path):
    return Path(path).read_text(encoding='utf-8-sig')


def rows(name):
    with (ROOT/(name+'.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def clean(t):
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', t)


def norm(t):
    # 分卷本仅撤去跨卷链接指令，仍保留包围印字的这一对花括号。
    return re.sub(r'\s+', '', LINK.sub('', t))


def digest(t):
    return hashlib.sha256(norm(t).encode('utf-8')).hexdigest()


def group(s, start):
    depth = 1
    for m in re.finditer(r'\\[{}\\]|[{}]', s[start:]):
        depth += int(m[0] == '{')-int(m[0] == '}')
        if not depth:
            return s[start:start+m.start()]
    raise ValueError('分组未闭合 '+s[start:start+64])


def origin(num):
    return '清单三 B 第 %d 项'%ADDED[num] if num in ADDED else '第二分册'


def page_info(n):
    return dict(文件页=str(n), 原印页='未印' if n==1 else str(n+3))


def targets(book, bound):
    full = clean(book)
    keys = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', full))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', full))
    blocks = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', full)
    for scope, body in zip(blocks[1::2], blocks[2::2]):
        keys.update('new:'+scope+':'+m[1] for m in ITEM.finditer(body))
    if bound:
        cuts = [book.index('% BEGIN '+f) for f in (
            'text/ch0_01_07.tex', 'text/ch1.tex', 'text/ch2.tex',
            'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')]
        for chapter, (a, b) in enumerate(zip(cuts, cuts[1:])):
            keys.update('para:'+str(chapter)+':'+q for q in
                        re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',clean(book[a:b])))
        keys.update('errIII:'+q for q in re.findall(r'\\errIII\{([^{}]+)\}',full))
    return keys,labels


def audit(book):
    first, last = '% BEGIN fascicle2-cover.tex', '% END section7-body.tex'
    require(book.count(first) == book.count(last) == 1, '分册起止标记重缺')
    v = clean(book[book.index(first):book.index(last)])
    require(not re.search(r'\\(?:includegraphics|pdfximage|input|include|includepdf)\b', v),
            '出现外置图像或文件，请复核可编辑性')
    # layout.adjust 为防断行把三个箭头合排为一个公式。只还原本条的整段固定字样。
    original = r'蕴含关系 d) $\Rightarrow$ a) $\Rightarrow$ b) $\Rightarrow$ c) 都是直接的。对最后一步，须用（4.6.10）'
    printed = r'蕴含关系 $\,\mathrm{d)}\Rightarrow\mathrm{a)}\Rightarrow\mathrm{b)}\Rightarrow\mathrm{c)}$ 都是直接的。对最后一步，须用（4.6.10）'
    if printed in v:
        require(v.count(printed)==1 and original not in v,'（4.6.10）引句重出')
        v = v.replace(printed,original)
    bound = '% BEGIN text/ch2.tex' in book
    keys, labels = targets(book, bound)
    data = {key: [] for key in TABLES}
    marks = list(PAGE.finditer(v))
    require([m[1] for m in marks] == NAMES, '文件页与原印页标顺序有变')
    cuts = [m.start() for m in marks]
    chunks = [v[m.end():z] for m,z in zip(marks,cuts[1:]+[len(v)])]
    chunks[0] = v[:cuts[0]] + chunks[0]

    def page(pos):
        return max(1,bisect.bisect_right(cuts,pos))

    heads = {m[2]:(page(m.start()),m[1]) for m in HEAD.finditer(v)}
    require(len(heads)==len(list(HEAD.finditer(v)))==64,'正文节题重缺')
    entries = {}
    for m in ITEM.finditer(v):
        n = page(m.start())
        num = m[1]
        target = 'new:IV-'+num[0]+':'+num
        require(keys[target] == 1 and num not in entries,'条号重缺 '+num)
        entries[num] = n
        title = '条' if m[0].startswith(r'\egap') else group(v,m.end()+1)
        data['items'].append(dict(page_info(n),条号=num,体裁=title,目标=target,来源=origin(num)))
    require(len(entries)==569 and sum(q.count('.')==3 for q in entries)==49,'条目数量有变')
    local = set(re.findall(r'\\(?:hypertarget|label)\{([^{}]+)\}',v))
    local.update(z['目标'] for z in data['items'])
    refs = defaultdict(list)
    for m in LINK.finditer(v):
        t = m[1] or m[2]
        require((keys if m[1] else labels)[t] == 1,'链接目标重缺 '+t)
        display = group(v,m.end()+1)
        if re.fullmatch(r'\d+\.\d+\.\d+(?:\.\d+)?',display):
            require(display == t.rsplit(':',1)[1],'引用与所指条号不符 '+display+' '+t)
        if t in NAMES and display.isdigit():
            require(t.endswith(':'+display),'显示的页码错误 '+t)
        refs[t].append((page(m.start()),display))
    require(all(refs[t] for t in NAMES),'存在没有页码回引的原页')
    for t,seq in sorted(refs.items()):
        cross = re.match(r'(?:para|errIII|ref|cons|flat|cov|hypt|lim):|eq:(?:[012]|III):|bib:III\.|heading:[1-3]:|orig:I{1,3}[:.]',t)
        scope = '本分册' if t in local else ('跨卷' if cross else '同卷其他分册')
        data['references'].append(dict(目标=t,范围=scope,次数=str(len(seq)),
            引用所在文件页=' '.join(str(p) for p,_ in seq),引文指纹=digest(repr(seq))))
    errata = {}
    for m in re.finditer(r'\\hypertarget\{(err3a:iv2:[^{}]+|err3b:(?:1[7-9]|2[0-7]))\}',book):
        t = m[1]
        if t.endswith(':b36'):
            continue
        prev = re.findall(r'\\OrigPage\{(\d+)\}',book[:m.start()])
        require(prev and t in refs and t not in errata,'清单三的引文或页标有变 '+t)
        errata[t] = prev[-1]
        data['errata'].append(dict(第四分册原印起页=prev[-1],部分=t[4].upper(),
            目标=t,第二分册引用原页=' '.join(str(n+3) for n,_ in refs[t])))
    require(len(errata)==31 and sum(t.startswith('err3a:') for t in errata)==20,
            '清单三涉及本册的定位数有变')
    tagged = []
    eqs = data['equations']
    for m in DISP.finditer(v):
        if m[3] is not None and r'\tag{' not in m[3]:
            continue
        pieces = m[2].split(r'\\') if m[1]=='align' else [m[2] or m[3]]
        for row in pieces:
            pairs = re.findall(r'\\tag\{([\d.]+)\}\s*\\label\{([^{}]+)\}',row)
            require(len(pairs)==1,'式号与标签重缺 '+row[:65])
            num,t = pairs[0]
            require(t=='eq:IV:'+num and labels[t]==1,'公式号与标签不符 '+num)
            tagged.append((m.start(),m.end(),num))
            eqs.append(dict(page_info(page(m.start())),式序=str(len(eqs)+1),公式号=num,
                形式='带号图' if r'\begin{tikzcd}' in row else '公式',来源=origin(num),
                目标=t,本册引用数=str(len(refs.get(t,[]))),源码指纹=digest(row)))
    require(len(eqs)==v.count(r'\tag{')==v.count(r'\label{')==145,'式号数或标签数有变')
    require(len({row['公式号'] for row in eqs})==145,'带号式重复')
    figs = data['diagrams']
    for m in FIG.finditer(v):
        tag = next((t for a,z,t in tagged if a<m.start()<z),'')
        arrows = re.findall(r'\\arrow\[([lrud]+)(?=,|\])',m[1])
        require(len(arrows)==len(re.findall(r'\\(?:arrow|ar)\b',m[1])),'箭头形式有变')
        figs.append(dict(page_info(page(m.start())),图序=str(len(figs)+1),式号=tag,
                         箭头数=str(len(arrows)),方向码=' '.join(arrows),源码指纹=digest(m[1])))
    require(len(figs)==v.count(r'\begin{tikzcd}')==25 and
            sum(int(z['箭头数']) for z in figs)==134,'交换图或箭头数有变')
    require([z['式号'] for z in figs if z['式号']]==
            [z['公式号'] for z in eqs if z['形式']=='带号图'],'带号图和式号序列不符')
    notes = data['footnotes']
    spans = []
    for m in NOTE.finditer(v):
        body = group(v,m.end())
        end = m.end()+len(body)+1
        if m[1]=='origfootnote':
            title,kind = '原注','初刊原注'
        elif m[1]=='transnote':
            title,kind = '译注','译注'
        elif m[1]=='cmt':
            title,kind = body,'具编号校注'
            require(v[end]=='{','校注缺少正文 '+title)
            body = group(v,end+1)
            end += len(body)+2
        else:
            if body.startswith(r'\textbf{'):
                title = group(body,8).rstrip('。')
            elif body.startswith(('本附注、公式','引自第四分册')):
                title = '后出增补出处'
            elif body.startswith('对读 J.'):
                title = '译者外文参照'
            else:
                raise ValueError('脚注来源待核 '+body[:42])
            kind = '后出校改说明' if title.startswith(('作者','后出')) else '译者说明'
            if kind=='后出校改说明' and r'\textbf{译者' in body:
                kind = '后出校改兼译注'
        notes.append(dict(page_info(page(m.start())),注序=str(len(notes)+1),形式=m[1],
                          类别=kind,标识=title,源码指纹=digest(body)))
        spans.append((m.start(),end))
    require(len(notes)==543 and [z['原印页'] for z in notes if z['类别']=='初刊原注']==
            ['24','64','67','123','127','192'],'原注页次或注数有变')
    for m in re.finditer(r'\\(textbf|textit|emph)\{',v):
        if any(a<=m.start()<z for a,z in spans):
            continue
        title = group(v,m.end())
        if not title.startswith(('译者','作者','译注')) or len(title)>115:
            continue
        heads2 = data['headings']
        heads2.append(dict(page_info(page(m.start())),标识序=str(len(heads2)+1),形式=m[1],
                           标识=LINK.sub('',title).replace('{','').replace('}','').rstrip('。'),
                           源码指纹=digest(title)))
    for m in re.finditer(r'\\makebox\[2\.8em\]\[l\]\{\[(\d+)\]\}\\hypertarget\{([^{}]+)\}\{\}([^\n]+)',v):
        t = m[2]
        require(page(m.start())==221 and keys[t]==1 and t.endswith(':'+m[1]),'书目号异常 '+t)
        data['bibliography'].append(dict(page_info(221),序号=m[1],目标=t,
            本册引用数=str(len(refs.get(t,[]))),源码指纹=digest(m[3])))
    require([z['序号'] for z in data['bibliography']]==list(map(str,range(33,39))),'续书目重缺')
    dest = {'heading:IV:'+x: p for x,(p,_) in heads.items()}
    dest.update({z['目标']:int(z['文件页']) for z in data['items']})
    toc = data['contents']
    idx = data['indices']
    ordered = []
    for n in range(222,229):
        for line in chunks[n-1].splitlines():
            if ' & ' not in line or not line.endswith(r'\\'):
                continue
            p = n+3
            parts = line[:-2].split(' & ')
            if p<229:
                keys2 = [k[1] for k in LINK.finditer(parts[1])]
                require(len(parts)==2 and keys2 and all(t in dest for t in keys2),'索引条号有变 '+line)
                idx.append(dict(page_info(n),类别='记号' if p==225 else '术语',
                    索引行=str(len(idx)+1),印字条号=' '.join(t.rsplit(':',1)[-1] for t in keys2),
                    对应正文原印页=' '.join(str(dest[t]+3) for t in keys2),源码指纹=digest(line)))
                continue
            m = re.fullmatch(r'\\hyperlink\{orig:IV\.2:(\d+)\}\{\1\}',parts[-1])
            require(len(parts)==3 and m,'目录行缺少原页指向 '+line)
            num = parts[0].replace(r'\S\,','')
            title = parts[1]
            if num in heads:
                h = r'\hyperlink{heading:IV:'+num+'}{'
                require(title.startswith(h) and title.endswith('}'),'目录题名指向错误 '+line)
                title = title[len(h):-1]
                require(heads[num]==(int(m[1])-3,title),'目录题名或正文起页不符 '+line)
                ordered.append(num)
            toc.append(dict(page_info(n),目录行=str(len(toc)+1),节次=num,题名=title,
                            指向原印页=m[1],源码指纹=digest(line)))
    require(ordered==list(heads) and len(toc)==68 and len(idx)==131,'目录或索引行数有变')
    require([sum(q['原印页']==str(p) for q in idx+toc) for p in range(225,232)]==
            [22,37,48,24,22,33,13],'逐页目录及索引行数有变')
    require(v.count('$')%2==0 and len(re.findall(r'(?<!\\)\\\[',v))==
            len(re.findall(r'(?<!\\)\\\]',v)),'数学分隔符不配对')
    for n,(name,chunk) in enumerate(zip(NAMES,chunks),1):
        counts = [str(sum(z['文件页']==str(n) for z in data[k])) for k in TABLES[:5]]
        data['pages'].append(dict(page_info(n),目标=name,页码回引数=str(len(refs[name])),
            条数=counts[0],带号式数=counts[1],图数=counts[2],脚注数=counts[3],另段标识数=counts[4],
            行内定界符数=str(chunk.count('$')),方括号行间式及无号对齐式起数=str(
                len(re.findall(r'(?<!\\)\\\[|\\begin\{align\*\}',chunk))),源码指纹=digest(chunk)))
    return data,bound


def verify(book, strict=False, sources=None):
    data,bound = audit(read(book))
    changes = []
    for k,ls in data.items():
        old = rows(k)
        if k=='references' and not bound:
            old = [z for z in old if z['范围']!='跨卷']
        require(len(old)==len(ls),k+' 行数有变')
        for j,(new,ref) in enumerate(zip(ls,old),2):
            for field,value in new.items():
                if value==ref.get(field):
                    continue
                if field in ('源码指纹','引文指纹'):
                    changes.append((k,j))
                else:
                    raise ValueError((k,j,field,value,ref.get(field)))
    if sources is not None:
        for src in rows('sources'):
            h = hashlib.sha256()
            with (sources/src['原件']).open('rb') as f:
                for block in iter(lambda:f.read(1<<20),b''):
                    h.update(block)
            require(h.hexdigest()==src['SHA256'],'法文底本指纹变更 '+src['原件'])
    if changes:
        print('请复核以下表及行的内容变化',changes)
        require(not strict,'严格模式不接受指纹变化')
    print('合订稿' if bound else '第四卷','复查通过。第四章第二分册文件页 228，带号式 145，图 25，',
          '原注 6，续书目 6，索引 131，目录 68，链接',sum(int(z['次数']) for z in data['references']))


if __name__=='__main__':
    ap = argparse.ArgumentParser(description='复核第四章第二分册的页标、式图、原注和篇末诸表')
    ap.add_argument('book',type=Path,help='single.tex 或 EGA-IV.tex')
    ap.add_argument('--strict',action='store_true',help='另核各项正文及引文指纹')
    ap.add_argument('--sources',type=Path,help='含 sources.csv 所列法文 PDF 的目录')
    args = ap.parse_args()
    verify(args.book,args.strict,args.sources)
