"""第三卷两分册所引同调代数和层论文献的缩写。"""
from delta import apply


def revise(book):
    return apply(book, 'r956')


def reader(book):
    import re
    body = book[book.index('% BEGIN text/ch0_08_13.tex'):book.index('% END continuations/iii2_78_79.tex')]
    LOCATIONS = (
        (('1', '5'), '8.1.1', '（\\hyperlink{ref:III:6}{T}，1.7，d 项及 \\hyperlink{bib:III.1:29}{[29]}）'),
        (('1', '5'), '8.1.2', '（\\hyperlink{ref:III:6}{T}，1.2）'),
        (('1', '5'), '8.1.2', '（\\hyperlink{ref:III:6}{T}，1.7，d 项）'),
        (('1', '7'), '8.1.5', '（\\hyperlink{ref:III:6}{T}，1.2）'),
        (('1', '7'), '8.1.5', '（\\hyperlink{ref:III:6}{T}，1.2）'),
        (('1', '8'), '8.1.9', '（\\hyperlink{ref:III:6}{T}，1.8）'),
        (('1', '9'), '8.2.1', '（\\hyperlink{ref:III:6}{T}，1.2）'),
        (('1', '124'), '4.1.3', '（\\hyperlink{ref:III:4}{G}，II，4.9.1）'),
        (('1', '130'), '4.2.1', '（\\hyperlink{ref:III:4}{G}，II，4.9.1）'),
        (('1', '130'), '4.2.2', '（\\hyperlink{ref:III:4}{G}，II，4.15.2）'),
        (('1', '138'), '4.5.1', '（\\hyperlink{ref:III:6}{T}，4.2）'),
        (('1', '138'), '4.5.1', '（\\hyperlink{ref:III:6}{T}，4.2.2）'),
        (('1', '139'), '4.5.1', '（\\hyperlink{ref:III:6}{T}，4.2）'),
        (('1', '141'), '4.6.1', '（\\hyperlink{ref:III:4}{G}，II，4.9.1）'),
        (('1', '145'), '4.7.1', '（\\hyperlink{ref:III:4}{G}，II，4.9.1）'),
        (('2', '8'), '6.2.6', '（\\hyperlink{ref:III:4}{G}，II，3.10.1）'),
        (('2', '10'), '6.3.2', '（\\hyperlink{ref:III:2}{M}，VI，2.1）'),
        (('2', '12'), '6.3.8', '（\\hyperlink{ref:III:2}{M}，V，1.1）'),
        (('2', '20'), '6.5.12', '（\\hyperlink{ref:III:2}{M}，V，1.2）'),
        (('2', '21'), '6.6.1', '（\\hyperlink{ref:III:4}{G}，II，5.1）'),
        (('2', '24'), '6.6.7', '（\\hyperlink{ref:III:4}{G}，II，5.7.1）'),
        (('2', '28'), '6.7.5', '（\\hyperlink{ref:III:2}{M}，XVII，1.2）'),
        (('2', '62'), '7.6.4', '（\\hyperlink{ref:III:2}{M}，XV）'),
        (('2', '64'), '7.6.11', '（\\hyperlink{ref:III:2}{M}，V，7.2）'),
    )
    ENTRIES = {r[2] for r in LOCATIONS}
    rows = []
    for begin, end in ((r'\egapar{8.1.1}',r'\egapar{8.2.2}'),(r'\egapar{4.1.3}',r'\hypertarget{orig:III.1:146}{}'),
                       (r'\egap{6.2.6}',r'\hypertarget{orig:III.2:65}{}')):
        i = body.index(begin)
        region = body[i:body.index(end, i+1)]
        for m in re.finditer(r'（(\\hyperlink\{ref:III:[246]\}\{[MGT]\}，[^（）]{0,80})）',region):
            if m[0] not in ENTRIES:
                continue
            before = body[:i+m.start()]
            page = re.findall(r'\\hypertarget\{orig:III\.([12]):(\d+)\}',before)[-1]
            item = re.findall(r'\\ega(?:par|statement|p|s)\{([\d.]+)\}',before)[-1]
            if (page,item,m[0]) not in LOCATIONS:
                continue
            if rows and rows[-1][:2] == [page,item]:
                rows[-1][-1] += '，'+m[1]
            else:
                rows.append([page,item,m[1]])
    if len(rows)!=21 or sum(x[2].count(r'\hyperlink{ref:III:') for x in rows)!=24:
        raise ValueError('缩写引文与逐印记录不合')
    lines=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\markboth{第三卷　凝聚层的上同调研究}{同调代数和层论文献的缩写}
\noindent\textbf{第三卷两分册引文核对表}\par
\noindent 下表按第三卷分册页码排列。相同条目在同页内两引同一文献时，按初印顺序分列。第 8 节属第 0 章，其余各节属第 III 章。\par\medskip
\begin{center}
\small
\begin{tabular}{@{}clll@{}}
分册 & 本册页 & 条号 & 引文\\
\hline"""]
    for (part,page), item, text in rows:
        lines.append(' & '.join([part,page,item,text])+r'\\')
    lines.append(r"""\hline
\end{tabular}
\end{center}""")
    k = book.index(r'\transnote{原印作“G，II，$4\;9.1$')
    lines.append(r'\noindent\textbf{第一分册第 130 页（4.2.1）译注。}'+book[k+len(r'\transnote{'):book.index('}',k)]+r'\par')
    lines.append(r'\clearpage\noindent\textbf{第三卷第一分册续书目节录}\par\smallskip')
    k = book.index(r'\noindent\textbf{译者说明。}',book.index(r'\chapter{第三卷第一部分参考文献（续）}'))
    lines.append(book[k:book.index(r'\begin{enumerate}',k)])
    k = book.index(r'\hypertarget{bib:III.1:29}{}')
    lines += [r'\par\smallskip\noindent [29] '+book[k:book.index(r'\end{enumerate}',k)],r'\par\medskip\noindent\textbf{第一卷书目节录}\par']
    for num in ('2','4','6','14'):
        k = book.index(r'\hypertarget{ref:III:'+num+'}{}')
        lines += [r'\par\smallskip\noindent ['+num+'] '+book[k:book.index(r'\bibitem[',k)]]
    return '\n'.join(lines)+'\n'
