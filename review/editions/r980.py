"""第四章第二分册第 7 节的形式纤维、卓越环及几何正则点集。"""
from delta import apply


def revise(book):
    return apply(book, 'r980')


def reader(book):
    import re
    from collections import defaultdict

    lo, hi, sections = 182, 223, (7,)
    start = book.index('% BEGIN fascicle2-cover.tex')
    v = book[start:book.index('% END section7-body.tex', start)]
    page = re.compile(r'\\hypertarget\{orig:IV\.2:(\d+)\}\{\}')
    heads = re.compile(
        r'\\subsection\{([^\n]+?)\}\\hypertarget\{heading:IV:([\d.]+)\}\{\}[\s%]*'
        r'(?:\\hypertarget\{orig:IV\.2:\d+\}\{\}[\s%]*)?(\\src\{[^\n]*\})')
    disp = re.compile(r'\\begin\{(equation|align)\}[\s\S]*?\\end\{\1\}|(?<!\\)\\\[[\s\S]*?(?<!\\)\\\]')
    marks = list(page.finditer(v))
    body = {int(a[1]): v[a.end():b.start()] for a, b in zip(marks, marks[1:])}
    if hi == 86:
        body[hi] = body[hi].split(r'\section{', 1)[0]
    rows = [r'\raggedbottom', r'\section*{第四章第二分册\quad 原页对照与公式校样}',
            '原印第 %d 至 %d 页。页栏逐个页码链接到下列校样，分卷与合订本中链接到相应正文。' % (lo, hi)]
    rows.append(r'\begingroup\small')
    seen = set()
    if sections in ((6,), (7,)):
        sec = sections[0]
        body[lo] = body[lo].split(r'\hypertarget{heading:IV:%d}{}' % sec, 1)[1]
        if sec == 6:
            body[hi] = body[hi].split('% END section6-body.tex', 1)[0]
        intro = body[lo].strip().splitlines()[0]
        rows.extend([r'\par\medskip\noindent\textbf{第 %d 节引言}' % sec, intro])
        seen.update(int(k) for k in re.findall(r'\\hyperlink\{orig:IV\.2:(\d+)\}', intro))
    for h in heads.finditer(v):
        if int(h[2].split('.')[0]) in sections:
            rows.extend([r'\par\smallskip\noindent\textbf{%s\quad %s}' % (h[2], h[1]), h[3]])
            seen.update(int(k) for k in re.findall(r'\\hyperlink\{orig:IV\.2:(\d+)\}', h[3]))
    rows.append(r'\par\endgroup')
    if seen != set(range(lo, hi+1)):
        raise ValueError('小节页栏覆盖不全')
    ann = defaultdict(list)
    for p in range(lo,hi+1):
        for h in re.finditer(r'\\origfootnote\{', body[p]):
            level = 1
            for z in re.finditer(r'(?<!\\)[{}]', body[p][h.end():]):
                level += 1 if z[0] == '{' else -1
                if not level:
                    ann[p].append(body[p][h.end():h.end()+z.start()])
                    break
            if level:
                raise ValueError('原注未闭合')
    rows.extend([r'\clearpage', r'\noindent\textbf{页次与条号}\par',
                 r'条号限本节在该页开始的正文条目和依作者指示补入的条目。式数按带号陈列式计。带号图也计入式数。'])
    count = hi-lo+1
    cols = (count+26)//27
    size = (count+cols-1)//cols
    for start in range(lo, hi+1, size):
        if start != lo:
            rows.append(r'\clearpage')
        rows.extend([r'\par\medskip\noindent\small',
                     r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}rrllrrr@{}}',
                     r'\hline 原页 & 文件页 & 首条 & 末条 & 式 & 图 & 原注 \\ \hline'])
        for p in range(start, min(hi+1,start+size)):
            s = body[p]
            ids = re.findall(r'\\ega[ps]\{([\d.]+)\}', s)
            qty = s.count(r'\tag{'), s.count(r'\begin{tikzcd}'), len(ann[p])
            rows.append(r'\hypertarget{orig:IV.2:%d}{%d} & %d & %s & %s & %d & %d & %d \\' %
                        (p, p, p-3, ids[0] if ids else '—', ids[-1] if len(ids)>1 else '—', *qty))
        rows.extend([r'\hline\end{tabular*}\par\normalsize'])
    for p, notes in sorted(ann.items()):
        for note in notes:
            rows.append(r'\par\medskip\noindent\textbf{第 %d 页原注}\quad %s\par' % (p, note))
    rows.extend([r'\clearpage', r'\noindent\textbf{带号陈列式与交换图}\par'])
    later = {'3.1.10.3':'第四分册第 348 页清单三 B 第 17 项',
             '3.1.10.4':'第四分册第 348 页清单三 B 第 17 项',
             '4.2.1.5':'第四分册第 349 页清单三 B 第 19 项',
             '6.2.4.1':'第四分册第 350 页清单三 B 第 22 项'}
    last = None
    for p in range(lo,hi+1):
        for m in disp.finditer(body[p]):
            s = m[0]
            tags = re.findall(r'\\tag\{([^{}]+)\}', s)
            if not (tags or r'\begin{tikzcd}' in s):
                continue
            if tags and int(tags[0].split('.')[0]) not in sections:
                continue
            head = '第二分册第 %d 页' % p
            if tags and tags[0] in later:
                head += '，依' + later[tags[0]] + '增补'
            if head != last:
                rows.append(r'\par\Needspace{6\baselineskip}\noindent\textbf{%s}\par' % head)
                last = head
            rows.append(s)
    if sections == (5,):
        rows.extend([r'\par\medskip', r'\renewcommand{\newscope}{IV-5}',
                     r'\noindent\textbf{原印第 106 页首条}\par',
                     body[106].split(r'\egas{5.7.9}', 1)[0].lstrip('% \n'),
                     r'\par\medskip\noindent\textbf{原印第 112 页定义与译注}\par',
                     r'\egas{5.9.9}' + body[112].split(r'\egas{5.9.9}', 1)[1].split(r'\egas{5.9.10}', 1)[0],
                     r'\clearpage', r'\noindent\textbf{原印第 114 页首条}\par',
                     body[114].split(r'\subsection', 1)[0].lstrip('% \n')])
    if sections == (6,):
        intro = (
            body[134].strip().split('\n', 1)[-1].rstrip() + body[135].lstrip('% \n').split(r'\subsection', 1)[0])
        rows.extend([r'\clearpage', r'\noindent\textbf{第 6 节引言，原印第 134 至 135 页}\par',
                     intro, r'\par\medskip\noindent\textbf{原印第 177 页锥的方程与校记}\par',
                     body[177].lstrip('% \n').split(r'\egap{6.15.3}', 1)[0] + r'\par'])
    if sections == (7,):
        rows.extend([r'\clearpage', r'\renewcommand{\newscope}{IV-7}',
                     r'\noindent\textbf{第 7 节引言，原印第 182 页}\par',
                     body[182].strip().split('\n', 1)[-1].rstrip().split(r'\Needspace',1)[0],
                     r'\par\medskip\noindent\textbf{原印第 183 页首条}\par',
                     r'\egas{7.1.1}'+body[183].split(r'\egas{7.1.1}',1)[1].split(r'\egas{7.1.2}',1)[0],
                     r'\clearpage',r'\noindent\textbf{原印第 223 页（7.9.10，ii）与译者反例}\par',
                     body[223].lstrip('% \n').split('% end r562',1)[0]])
    return '\n'.join(rows) + '\n'
