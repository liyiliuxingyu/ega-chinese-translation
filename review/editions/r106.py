"""Finite type complexes, Euler characteristic and sheaf cohomology, 0 III 11.9-12.1.3."""
from delta import apply


def revise(book):
    return apply(book, 'r106')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{14\baselineskip}'+'\n'+r'\subsection{关于有限型复形的一个引理}',r'\egapar{12.1.4}')
    assert body.count(r'\egastatement{')==5 and body.count(r'\egapar{')==4
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\begin{tikzcd}')==5 and body.count(r'\end{tikzcd}')==5
    assert body.count(r'\tag{')==12 and body.count(r'\hypertarget{ss:0:')==12 and body.count(r'\hypertarget{coh:0:')==9
    toc=part(r'\hspace*{1em}11.9　关于有限型复形的一个引理 &',r'\hspace*{1em}12.2　')
    bib=''
    for n,short in [(4,'G'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    bib+=part(r'\item \hypertarget{bib:III.1:27}',r'\item \hypertarget{bib:III.1:28}').replace(r'\item ',r'\par\smallskip\noindent [27] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\notationitem{',r'\termitem{')) and any(s in l for s in ['ss:0:11.10.', 'coh:0:12.1.2'])) or l.startswith((r'\newcommand{\notationitem}',r'\newcommand{\termitem}'))]
    assert len(index)==6 and toc.count(' & ')==4
    split=next(i for i,a in enumerate(index) if a.startswith(r'\newcommand{\termitem}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{11}
\setcounter{subsection}{8}
\markboth{第 0 章　预备知识（续）}{第 11 节　同调代数的补充知识}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、术语、目录和书目节选}
\noindent\textbf{原著记号索引（11.10、12.1 各项）}\par
"""+'\n'.join(index[:split])+r"""
\bigskip
\noindent\textbf{原著术语索引（11.10、12.1 各项）}\par
"""+'\n'.join(index[split:])+r"""
\bigskip
\noindent\textbf{原著目录节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷及第三卷第一分册书目节选}\par
"""+bib+r"""
\endgroup
"""
