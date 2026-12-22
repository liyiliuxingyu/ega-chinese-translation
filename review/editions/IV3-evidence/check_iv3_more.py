"""增补核验第四章第三分册初印、后出增补及译注的位置。只读，限工程所用 TeX 形式。"""
import argparse
import bisect
from collections import Counter, defaultdict
import hashlib
from pathlib import Path
import re

import check_iv3 as prior


NAMES = ['leaf:IV.3:'+str(i) for i in (1, 2, 3)] + [
    'orig:IV.3:'+str(i) for i in range(5, 256)]
NUMBERED = set(NAMES[3:]) - {'orig:IV.3:252'}
TABLES = ('items', 'formula_rows', 'figure_places', 'footnotes', 'headings',
          'pages', 'contents', 'indices', 'bibliography', 'errata', 'references')
PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):IV\.3:\d+)\}\{\}')
ITEM = re.compile(r'\\ega[ps]\{([\d.]+)\}')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
HEAD = re.compile(r'(?m)^\\(?:sub)?section\{(.+?)\}\\hypertarget\{heading:IV:([\d.]+)\}\{\}')
DISP = re.compile(r'\\begin\{(equation\*?|align\*?)\}([\s\S]*?)\\end\{\1\}|(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]')
FIG = re.compile(r'\\begin\{(tikzcd|tikzpicture)\}([\s\S]*?)\\end\{\1\}')
NOTE = re.compile(r'\\(origfootnote|transnote|footnote)\{')
BRACE = re.compile(r'\\[{}\\]|[{}]')
ENTRY = re.compile(r'\d+\.\d+\.\d+(?:\.\d+)?')
ADDED = {'8.10.3.1': (28, 352), '8.12.12': (30, 352), '10.4.12': (31, 353),
         '10.4.13': (31, 355), '10.4.14': (31, 355), '10.4.12.1': (31, 354)}
# 依第三分册原印第 253、254、255 页三面分行录入，供正文页标和译本原目录交核。
TOC_PAGES = [
    [5,5,5,7,12,17,19,25,27,28,34,36,41,43,49,52,54,54,56,60],
    [62,67,71,76,83,88,95,95,97,101,101,104,107,109,110,112,114,
     116,117,119,132,143,150,154,157,159,160,170,173,173,174],
    [179,183,187,188,190,194,199,200,202,204,209,216,223,223,226,
     228,229,231,236,242,249,250,251]]
# 清单三 A 所指的原页，清单三 B 各项的订正、插入处。此处不用译注所附着的页替代。
A_PAGES = {'8.5.8':24, '8.10.1':36, '10.2.1':98, '10.4.11':104,
           '11.2.9':126, '11.3.4':134, '11.3.10':139, '11.7.5':159,
           '12.1.1':174, '14.2.1':202, '14.3.8':206, '14.5.7':218,
           '14.5.11':223, '15.4.2':230, '15.5.2':233, '15.6.10':242}
B_PAGES = ['37', '47', '48', '104', '141', '176 177', '190 191 194',
           '194 196 198 199', '199', '209', '211', '211', '212', '212',
           '214', '215', '234', '236', '237', '241']
# 依初印索引分行，斜线分隔同一行的不同条号。保留第 251 页的 11.10.7。
INDEX = ('''8.3.9 8.5.10 8.6.1 8.13.3 9.4.1 10.1.1 10.8.1 10.9.1 10.9.2 10.9.3 12.3.2
11.3.10 10.10.2 10.3.1 10.10.4 11.10.2 11.10.7 11.10.2 11.9.1 11.9.4 11.9.14
9.1.4 11.9.14/11.9.18 8.10.5.1 8.12.6 13.2.2/13.3.2 15.7.1 8.12.3 15.7.8 14.3.3
10.9.5 9.8.9 15.7.1 10.1.1 10.1.3 9.7.4 10.4.1 13.2.2/13.3.2 8.13.4 9.1.1
10.8.1 8.13.3 8.13.4/8.14.1 9.2.1/9.2.2 10.2.2 10.2.8 9.8.9 15.7.8 9.8.9
10.9.3 9.8.9 10.9.5 10.10.2''').split()
AUTHORS = {
    6: ('8.1.3', '代数闭域上的有理点与复解析拓扑中的固有性。'),
    46: ('8.12.8', '第 9 节没有用到（8.12.8）至（8.12.11）。'),
    47: ('8.12.12', '后出注。（13.1.4）的证明没有用到本条及其推论。'),
    115: ('第 11 节导言', '允许以任意赋环空间乃至赋环拓扑斯为参数空间。'),
    117: ('11.1.2', '用正合列、Tor、平坦性判据和中山引理证明第 0 章（10.2.4）。')}


def require(test, msg):
    if not test:
        raise ValueError(msg)


def clean(t):
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', t)


def digest(t):
    # 分卷时跨卷链接只保留印字和花括号。引文去向另有逐项检查。
    return hashlib.sha256(re.sub(r'\s+', '', LINK.sub('', t)).encode()).hexdigest()


def group(s, start):
    require(s[start-1:start] == '{', '缺少起始花括号 '+s[start-16:start+36])
    depth = 1
    for m in BRACE.finditer(s, start):
        depth += int(m[0] == '{') - int(m[0] == '}')
        if not depth:
            return s[start:m.start()]
    raise ValueError('分组未闭合 '+s[start:start+64])


def page_info(n):
    return dict(文件页=str(n), 原印页='未印' if n<4 else '未印（推定252）' if n==251 else str(n+1))


def source(num, n):
    if num in ADDED:
        b,p = ADDED[num]
        return dict(出处='第四分册清单三 B 第 %s 项'%b, 出处原印起页=str(p))
    return dict(出处='第三分册', 出处原印起页=str(n+1))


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
        for chapter, (a,b) in enumerate(zip(cuts,cuts[1:])):
            keys.update('para:'+str(chapter)+':'+q for q in
                        re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',clean(book[a:b])))
        keys.update('errIII:'+q for q in re.findall(r'\\errIII\{([^{}]+)\}',full))
        keys.update('errata:I:'+q for q in re.findall(r'\\erritem\{([^{}]+)\}',full))
    return keys, labels


def check_links(v, page, keys, labels, data, before, bound):
    local = set(re.findall(r'\\(?:hypertarget|label)\{([^{}]+)\}',v))
    local.update(z['目标'] for z in data['items'])
    refs = defaultdict(list)
    for m in LINK.finditer(v):
        t = m[1] or m[2]
        display = group(v,m.end()+1)
        require((keys if m[1] else labels)[t]==1,'链接目标重缺 '+t)
        if ENTRY.fullmatch(display):
            if t=='note:IV:12.2.1:x':
                require(display=='4.7.14','原印无对应条号的引文有变')
            else:
                require(display==t.rsplit(':',1)[1],'显示条号与目标不符 '+display+' '+t)
        if t in NAMES:
            require(t in NUMBERED and t.endswith(':'+display) and display.isdigit(),
                    '未印页或显示页码异常 '+t)
        refs[t].append((page(m.start()),display))
    pages = set(refs) & set(NAMES)
    require((before and len(pages)==126) or (not before and pages==NUMBERED), '原页回引范围有变')
    old = 0
    src_pages = set()
    for m in re.finditer(r'\\src\{',v):
        s = group(v,m.end())
        rg = re.fullmatch(r'\\hyperlink\{orig:IV\.3:(\d+)\}\{\1\} 至 (\d+)',s)
        if rg:
            old += 1
            seq = list(range(int(rg[1]),int(rg[2])+1))
        else:
            seq = [int(x) for x in re.findall(r'\\hyperlink\{orig:IV\.3:(\d+)\}\{\1\}',s)]
            require(seq and seq==list(range(seq[0],seq[-1]+1)) and
                    s=='、'.join(r'\hyperlink{orig:IV.3:%d}{%d}'%(p,p) for p in seq),
                    '逐页提示有缺漏 '+s)
        src_pages.update(seq)
    require(v.count(r'\src{')==136 and old==(114 if before else 0) and
            src_pages==set(range(5,256))-{252}, '页码提示总数或范围有变')
    for t,seq in sorted(refs.items()):
        cross = re.match(r'(?:para|errIII|errata|rep|ref|cons|flat|cov|coh|hypt|lim):'
                         r'|eq:(?:[012]|III):|bib:III\.|heading:[0-3]:|orig:I{1,3}[:.]|new:0-III:|new:III-',t)
        scope = '本分册' if t in local else '跨卷' if cross else '同卷其他分册'
        require(bound or scope!='跨卷','分卷仍有跨卷链接 '+t)
        data['references'].append(dict(目标=t, 范围=scope, 次数=str(len(seq)),
            引用所在文件页=' '.join(str(p) for p,_ in seq), 引文指纹=digest(repr(seq))))
    # 分卷本中去除跨卷链接后，无法区分原来不带链接的数字，故只查合订稿。
    if bound:
        left = []
        for m in re.finditer(r'\\(?:hyperlink\{[^{}]*\}|hyperref\[[^\]]+\])\{\d+(?:\.\d+)+\}'
                             r'|\\(?:ega[ps]|tag)\{[\d.]+\}|\\(?:label|hypertarget|hyperlink)\{[^{}]+\}'
                             r'|\\hyperref\[[^\]]+\]|(?<![\d.])(\d+\.\d+\.\d+(?:\.\d+)?)(?![\d.])',v):
            if m[1]:
                left.append((page(m.start())+1,m[1]))
        require(left==[(35,'8.5.2.6')]+[(92,'4.2.2')]*3+[(100,'3.2.2'),(104,'17.9.7'),
                        (158,'1.7.7.1'),(159,'6.5.11'),(180,'4.7.14')]+[(228,'11.6.4')]*2,
                ('未作超链的条号串有变',left))
    return refs


def check_changes(book, refs, data):
    seen = set()
    pattern = r'\\OrigPage\{(\d+)\}|\\hypertarget\{(err3a:iv3:[^{}]+|err3b:(?:2[8-9]|3[0-9]|4[0-7]))\}'
    orig = None
    for m in re.finditer(pattern,clean(book)):
        if m[1]:
            orig = m[1]
            continue
        t = m[2]
        require(orig and t in refs and t not in seen,'清单三定位或回引有变 '+t)
        seen.add(t)
        i = t.rsplit(':',1)[-1]
        pages = str(A_PAGES[i]) if t.startswith('err3a:') else B_PAGES[int(i)-28]
        last = {'30':'353', '31':'355', '32':'356', '34':'357', '44':'358'}.get(i,orig)
        data['errata'].append(dict(第四分册原印起页=orig, 第四分册原印末页=last,
            第四分册文件起页=str(int(orig)-1), 部分=t[4].upper(), 目标=t,
            第三分册所涉原页=pages, 第三分册回引所在原页=' '.join(str(n+1) for n,_ in refs[t]),
            说明='清单列94，实指194' if i=='35' else '订正说明接在定理末尾' if i=='37' else ''))
    require(len(seen)==36 and len(set(t for t in seen if t.startswith('err3a:')))==16,
            '第三分册所涉清单三项目数有变')


def check_math(v, page, labels, refs, data):
    equations,figures = prior.load_rows('equations.csv'), prior.load_rows('diagrams.csv')
    eqs = data['formula_rows']
    tagged = []
    for m in DISP.finditer(v):
        if r'\tag{' not in m[0]:
            continue
        rows = m[2].split(r'\\') if m[1]=='align' else [m[2] or m[3]]
        for row in rows:
            pairs = re.findall(r'\\tag\{([\d.]+)\}\s*\\label\{([^{}]+)\}',row)
            require(len(pairs)==1,'带号式或标签重缺 '+row[:66])
            num,t = pairs[0]
            n = page(m.start())
            prev = equations[len(eqs)]
            require(t==prev['标签']=='eq:IV:'+num and labels[t]==1 and
                    source(num,n)['出处原印起页']==prev['原印页'],'公式与原核验表不符 '+t)
            tagged.append((m.start(),m.end(),num))
            eqs.append(dict(page_info(n), 式序=str(len(eqs)+1), 公式号=num,
                形式='带号图' if r'\begin{tikzcd}' in row else '公式',
                **source(num,n), 本册引用数=str(len(refs.get(t,[]))), 源码指纹=digest(row)))
    require(len(eqs)==len(equations)==v.count(r'\tag{')==v.count(r'\label{')==105,'带号式重缺')
    figs = data['figure_places']
    for m in FIG.finditer(v):
        n = page(m.start())
        tag = next((num for a,z,num in tagged if a<m.start()<z),'')
        prev = figures[len(figs)]
        seq = len(figs)+1
        kind = ('题页所徽' if m[1]=='tikzpicture' else '译者补图' if seq==7 else
                '清单三 B 第 31 项' if seq in (12,13) else '第三分册')
        require(prev['环境']==m[1] and prev['清点序']==str(seq),'图序或环境有变')
        require((seq in (12,13) and prev['原印页']=='354') or
                (seq not in (12,13) and int(prev['文件页'])==n),'图的穿插页有变')
        figs.append(dict(page_info(n), 图序=str(seq), 形式=kind, 式号=tag,
                         对照原件=prev['原件'], 对照原印页=prev['原印页'], 源码指纹=digest(m[0])))
    require(len(figs)==len(figures)==27 and [x['式号'] for x in figs if x['式号']]==
            [x['公式号'] for x in eqs if x['形式']=='带号图'],'图号式号不符')
    require(v.count('$')%2==0 and len(re.findall(r'(?<!\\)\\\[',v))==
            len(re.findall(r'(?<!\\)\\\]',v)),'数学定界符不配对')


def check_notes(v, page, data):
    notes = data['footnotes']
    spans = []
    for m in NOTE.finditer(v):
        n = page(m.start())
        body = group(v,m.end())
        printed = ''
        if m[1]=='origfootnote':
            section, summary = AUTHORS[n]
            prior_mark = re.findall(r'\\(?:ega[ps]|section)\{([^{}]+)\}',v[:m.start()])[-1]
            require(prior_mark==('有限表示平坦态射的拓扑性质。平坦性判据' if n==115 else section),
                    '原注所在条变动 '+section)
            if n==47:
                kind,title,printed = '后出原注','清单三 B 第 30 项','IV.4 352'
            else:
                kind,title,printed = '初刊原注','原注','IV.3 '+str(n+1)
        elif m[1]=='transnote':
            kind,title = '译注','译注'
        else:
            if body.startswith(r'\textbf{'):
                title = group(body,8).rstrip('。')
            elif body.startswith('第四分册《勘误与增补》'):
                title = '后出增补出处'
            elif body.startswith('作者后出勘误。'):
                title = '作者后出勘误'
            else:
                raise ValueError('脚注来源待查 '+body[:40])
            kind = '校改说明' if title.startswith(('作者','后出')) else '译者说明'
        notes.append(dict(page_info(n), 注序=str(len(notes)+1), 形式=m[1], 类别=kind,
            标识=title, 作者原注出处=printed, 原注文件页=str(int(printed.split()[1])-1) if printed else '',
            原注所在条=section if printed else '', 原注对读=summary if printed else '', 源码指纹=digest(body)))
        spans.append((m.start(),m.end()+len(body)+1))
    require(len(notes)==719 and [z['作者原注出处'] for z in notes if z['作者原注出处']]==
            ['IV.3 7','IV.3 47','IV.4 352','IV.3 116','IV.3 118'],'脚注或原注页次变动')
    for m in re.finditer(r'\\(textbf|textit|emph)\{',v):
        if any(a<=m.start()<z for a,z in spans):
            continue
        title = group(v,m.end())
        if not title.startswith(('译者','作者','译注')) or len(title)>116:
            continue
        heads = data['headings']
        heads.append(dict(page_info(page(m.start())), 标识序=str(len(heads)+1), 形式=m[1],
            标识=LINK.sub('',title).replace('{','').replace('}','').rstrip('。'), 源码指纹=digest(title)))


def check_back(v, page, chunks, refs, keys, data):
    for m in re.finditer(r'\\hypertarget\{(bib:IV\.3:(\d+))\}\{\}\[\2\]([^\n]+)',v):
        t = m[1]
        require(page(m.start())==248 and keys[t]==1,'书目位置或目标有变 '+t)
        data['bibliography'].append(dict(page_info(248), 序号=m[2], 目标=t,
            本册引用数=str(len(refs.get(t,[]))), 源码指纹=digest(m[3])))
    require([z['序号'] for z in data['bibliography']]==['39','40'],'续书目重缺')
    heads = {}
    for m in HEAD.finditer(v):
        after = PAGE.match(v, m.end())
        n = page(m.end()) if after else page(m.start())
        title = m[1].replace(r'\texorpdfstring{\protect\\}{}','')
        heads['heading:IV:'+m[2]] = (n,title)
    require(len(heads)==len(list(HEAD.finditer(v)))==70,'节和小节有变')
    dest = {z['目标']:int(z['文件页']) for z in data['items']}
    toc,idx = data['contents'],data['indices']
    actual = []
    for p in (250,251,253,254,255):
        n = p-1
        targets = []
        for line in chunks[n-1].splitlines():
            if ' & ' not in line or r'\hyperlink{' not in line:
                continue
            row = line.removesuffix('*')
            require(row.endswith(r'\\'),'行终止符有变 '+row)
            cols = row[:-2].split(' & ')
            if p<253:
                links = [m[1] for m in LINK.finditer(cols[1])]
                require(len(cols)==2 and links and all(k in dest for k in links),
                        '索引链接或列数有变 '+line)
                require('/'.join(t.rsplit(':',1)[1] for t in links)==INDEX[len(idx)],
                        '初印索引所列条号不符 '+line)
                idx.append(dict(page_info(n), 类别='记号' if p==250 else '术语', 索引行=str(len(idx)+1),
                    中译=cols[0], 校记='本义见（11.10.8）' if len(idx)==16 else
                    '术语依初印，参清单三 B 第 34、35 项' if len(idx) in (25,37) else '',
                    所列条号=' '.join(t.rsplit(':',1)[1] for t in links),
                    正文对应原印页=' '.join(str(dest[t]+1) for t in links), 源码指纹=digest(line)))
                continue
            m = re.fullmatch(r'\\hyperlink\{orig:IV\.3:(\d+)\}\{\1\}',cols[-1])
            require(len(cols)==3 and m,'目录原页指向有误 '+line)
            num = cols[0].removeprefix('§')
            h = re.fullmatch(r'\\hyperlink\{(heading:[^{}]+)\}\{(.+)\}',cols[1])
            require(h,'目录题名指向有误 '+line)
            key,title = h.groups()
            targets.append(int(m[1]))
            if key in heads:
                page_n,body = heads[key]
                actual.append(key)
                require(key=='heading:IV:'+num and page_n+1==int(m[1]),'目录或正文的节次、起页有变 '+line)
                if num in ('13.2','13.3'):
                    require(title.startswith('等维态射') and body.startswith('局部等维态射'),'旧目与订正不符')
                else:
                    require(body==title,'目录与正文题名不符 '+line)
            elif key=='heading:IV:part3':
                body = '概形与概形态射的局部研究（续）'
                require(num=='第 IV 章' and int(m[1])==5 and title==body and body[:-3] in chunks[3],
                        '续题或卷首目录有变')
            else:
                body = title
                require(key=='heading:IV.3:'+m[1] and not num and
                        r'\egasection{'+title+r'}\hypertarget{'+key+'}' in chunks[int(m[1])-2],
                        '篇末目录有变 '+line)
            note = {'13.2':'正文依清单三 B 第 34 项','13.3':'正文依清单三 B 第 35 项',
                    '15.3':'原目录 Application，正文 Applications'}.get(num,'')
            toc.append(dict(page_info(n), 目录行=str(len(toc)+1), 节次=num, 目录题名=title,
                正文题名=body, 原印起页=m[1], 目标=key, 说明=note, 源码指纹=digest(line)))
        if p>=253:
            require(targets==TOC_PAGES[p-253],('与法文原目录起页不符',p,targets))
    require(actual==list(heads) and len(toc)==74 and len(idx)==53 and
            sum(z['类别']=='记号' for z in idx)==11 and sum(len(z['所列条号'].split()) for z in idx)==58,
            '目录或索引项目数有变')
    require('1964 年 11 月 15 日收到' in chunks[-1],'原目录末收稿日期有变')


def audit(book):
    require(book.count('% BEGIN section8-body.tex')==book.count('% END section13-15-body.tex')==1,
            '缺分册起止标记')
    v = clean(prior.fascicle(book))
    # 与 layout.adjust 对应。指纹仍以合排前的源码为准，不放宽标题、引文和式图的校验。
    for old,new in (
        (r'逆向论证末句所引',
         r'\vspace{0pt minus 2pt}逆向论证末句所引'),
        (r'\hypertarget{leaf:IV.3:1}{}',
         r'\hypertarget{leaf:IV.3:1}{}\markboth{第四章第三分册}{第四章第三分册}'),
        (r'\subsection{预概形的射影极限上的有限表示预概形}\hypertarget{heading:IV:8.8}{}',
         r'\subsection{预概形的射影极限上的有限表示预概形}\enlargethispage{1pt}\hypertarget{heading:IV:8.8}{}'),
        ('具体地，仍用上文多项式换底后的记号',
         r'\enlargethispage{1pt}具体地，仍用上文多项式换底后的记号'),
    ):
        require(v.count(new)<=1,'排版调整重出 '+new)
        v = v.replace(new,old)
    require(not re.search(r'\\(?:includegraphics|pdfximage|input|include|includepdf)\b',v),
            '出现外置图像或文件，请复核可编辑性')
    before = bool(re.search(r'\\src\{\\hyperlink\{orig:IV\.3:(\d+)\}\{\1\} 至 (\d+)\}',v))
    bound = '% BEGIN text/ch2.tex' in book
    keys,labels = targets(book,bound)
    data = {k:[] for k in TABLES}
    marks = list(PAGE.finditer(v))
    require([m[1] for m in marks]==NAMES and all(keys[t]==1 for t in NAMES),'原页定位重缺或顺序有变')
    cuts = [m.start() for m in marks]

    def page(pos):
        return max(1,bisect.bisect_right(cuts,pos))

    chunks = [v[m.end():z] for m,z in zip(marks,cuts[1:]+[len(v)])]
    chunks[0] = v[:cuts[0]]+chunks[0]
    numbers = set()
    for m in ITEM.finditer(v):
        n = page(m.start())
        num = m[1]
        section = num.split('.')[0]
        scope = '13-15' if int(section)>=13 else section
        t = 'new:IV-'+scope+':'+num
        require(keys[t]==1 and num not in numbers,'条头目标不唯一 '+t)
        numbers.add(num)
        title = '条' if m[0].startswith(r'\egap') else group(v,m.end()+1)
        data['items'].append(dict(page_info(n), 条号=num, 体裁=title, 目标=t, **source(num,n)))
    require(len(numbers)==524 and sum(num.count('.')==3 for num in numbers)==67,'条号数有变')
    main = defaultdict(list)
    for item in data['items']:
        num = item['条号']
        if num.count('.')==2:
            pref,end = num.rsplit('.',1)
            main[pref].append(int(end))
    require(len(main)==62 and all(a==list(range(1,len(a)+1)) for a in main.values()),'三层条号不连续')
    refs = check_links(v,page,keys,labels,data,before,bound)
    check_changes(book,refs,data)
    check_math(v,page,labels,refs,data)
    check_notes(v,page,data)
    check_back(v,page,chunks,refs,keys,data)
    counts = [Counter(x['文件页'] for x in data[k]) for k in TABLES[:5]]
    for n,(t,chunk) in enumerate(zip(NAMES,chunks),1):
        nums = [str(c[str(n)]) for c in counts]
        data['pages'].append(dict(page_info(n), 目标=t, 页码回引数=str(len(refs.get(t,[]))),
            条数=nums[0], 带号式数=nums[1], 图数=nums[2], 脚注数=nums[3], 另段标识数=nums[4],
            行内定界符数=str(chunk.count('$')), 无号行间式起数=str(
                sum(r'\tag{' not in m[0] for m in DISP.finditer(chunk))), 源码指纹=digest(chunk)))
    return data,bound,before


def check_witness(data):
    history = prior.load_rows('source_pages.csv')
    require(len(history)==254 and Counter(r['历史覆盖'] for r in history)=={'全页':224,'分段合齐':30},
            '原件表历史覆盖有变')
    by_num = {r['条号']:r for r in data['items']}
    for n,(r,p) in enumerate(zip(history,data['pages']),1):
        require(r['原件']=='EGAIV.3.pdf' and r['文件页']==p['文件页'] and r['原印页']==p['原印页']
                and r['定位']==p['目标'], '原件表次序或页号 '+str(n))
        actual = set(re.findall(r'(?:^| )(R\d+) ',r['原批次范围']))
        whole = r['全页批次']
        parts = [a for a in r['分段批次'].split('+') if a]
        expected = set(parts+([whole] if whole else []))
        # 每段说明还可能提到曾作旁证的其他批次。
        require(expected<=actual and ((whole and r['历史覆盖']=='全页') or
                (not whole and r['历史覆盖']=='分段合齐' and len(parts)>1)), '原件表批次 '+str(n))
        require((r['类别']=='空白')==(n==251) and ((r['本次看图']=='页码')==(not r['另核内容'])),
                '原件表范围 '+str(n))
    for r in data['indices']:
        for q in re.findall(r'（(\d+\.\d+\.\d+)）',r['校记']):
            require(q in by_num,'索引校记条号无着 '+q)
    for r in prior.load_rows('questions.csv'):
        q = re.match(r'[\d.]+',r['条目'])[0]
        item = by_num[q]
        source_file = 'EGAIV.3.pdf' if item['出处']=='第三分册' else 'EGAIV.4.pdf'
        require(source_file==r['原件'] and item['出处原印起页']==r['原印页'].split('–')[0],
                '设问起页或出处 '+q)


def baseline(key, bound, before):
    rows = prior.load_rows(key+'.csv')
    if before and key in ('pages','references'):
        old = {x['目标']:x for x in prior.load_rows('before988.csv')}
        for row in rows:
            t = row['目标']
            if t not in old:
                continue
            for field in (('页码回引数','源码指纹') if key=='pages' else ('次数','引用所在文件页','引文指纹')):
                row[field] = old[t][field]
        if key=='references':
            rows = [r for r in rows if r['次数']!='0']
    if key=='references' and not bound:
        rows = [r for r in rows if r['范围']!='跨卷']
    return rows


def verify(path, strict=False, sources=None):
    book = prior.read(path)
    data,bound,before = audit(book)
    check_witness(data)
    changes = []
    for key,ls in data.items():
        expected = baseline(key,bound,before)
        require(len(expected)==len(ls),(key,'行数有变',len(ls),len(expected)))
        for j,(new,old) in enumerate(zip(ls,expected),2):
            for field,value in new.items():
                if value==old.get(field):
                    continue
                if field in ('源码指纹','引文指纹'):
                    changes.append((key,j))
                else:
                    raise ValueError((key,j,field,value,old.get(field)))
    if sources:
        for src in prior.load_rows('sources.csv'):
            h = hashlib.sha256()
            with (sources/src['原件']).open('rb') as f:
                for block in iter(lambda:f.read(1<<20),b''):
                    h.update(block)
            require(h.hexdigest()==src['SHA256'],'原件指纹变更 '+src['原件'])
    if changes:
        print('请复核表的以下行',changes)
        require(not strict,'严格模式不接受未复核的内容变更')
    print('合订稿' if bound else '第四卷','R988 前的页码提示' if before else 'R988 逐页提示',
          '结构通过。文件页 254，条 524，脚注 719，初刊原注 4，后出原注 1，带号式 105，图 27，',
          '书目 2，索引 53，目录 74，引文数',sum(int(r['次数']) for r in data['references']))


if __name__=='__main__':
    q = argparse.ArgumentParser(description='增补检查第四章第三分册的页标、条号、脚注、目录和引文')
    q.add_argument('book',type=Path,help='含分册标记的合订稿或第四卷源码')
    q.add_argument('--strict',action='store_true',help='另查各项内容指纹')
    q.add_argument('--sources',type=Path,help='含 sources.csv 所列法文原件的目录')
    args = q.parse_args()
    verify(args.book,args.strict,args.sources)
