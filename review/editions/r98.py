"""Filtered limits, hypercohomology and hyperhomology, 0 III 11.5-6."""
from delta import apply


def revise(book):
    return apply(book, 'r98')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{10\baselineskip}'+'\n'+r'\subsection{超上同调中的归纳极限}',r'\subsection{函子相对于双复形的超同调}')
    assert body.count(r'\egastatement{')==9 and body.count(r'\egapar{')==8
    assert body.count(r'\begin{proof}')==6 and body.count(r'\end{proof}')==6
    assert body.count(r'\eproof')==1 and body.count(r'\finishproof')==1
    assert body.count(r'\tag{')==11 and body.count(r'\hypertarget{ss:0:')==28
    toc=part(r'\hspace*{1em}11.5　超上同调中的归纳极限 &',r'\hspace*{1em}11.7　')
    bib=''
    for n,short in [(2,'M'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    bib+=part(r'\item \hypertarget{bib:III.1:27}',r'\item \hypertarget{bib:III.1:28}').replace(r'\item ',r'\par\smallskip\noindent [27] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\notationitem{',r'\termitem{')) and r'ss:0:11.6.' in l) or l.startswith((r'\newcommand{\notationitem}',r'\newcommand{\termitem}'))]
    assert len(index)==8 and toc.count(' & ')==2
    split=next(i for i,a in enumerate(index) if a.startswith(r'\newcommand{\termitem}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{11}
\setcounter{subsection}{4}
\markboth{第 0 章　预备知识（续）}{第 11 节　同调代数的补充知识}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、术语、目录及书目节选}
\noindent\textbf{原著记号索引（11.6 各项）}\hypertarget{orig:III.1:162}{}\par
"""+'\n'.join(index[:split])+r"""
\bigskip
\noindent\textbf{原著术语索引（11.6 各项）}\par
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
