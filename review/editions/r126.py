"""Limits of sheaves and associated gradeds, 0 III 13.3-13.4."""
from delta import apply


def revise(book):
    return apply(book, 'r126')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{12\baselineskip}'+'\n'+r'\subsection{应用：层的射影极限的上同调}',r'\subsection{滤过复形谱序列的射影极限}')
    assert body.count(r'\egastatement{')==4 and body.count(r'\egapar{')==3
    assert body.count(r'\begin{proof}')==3 and body.count(r'\end{proof}')==3
    assert body.count(r'\begin{tikzcd}')==0 and body.count(r'\end{tikzcd}')==0
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{lim:0:')==14
    assert body.count(r'\hypertarget{orig:III.1:')==4
    toc=part(r'\hspace*{1em}13.3　应用：层的射影极限的上同调 &',r'\hspace*{1em}13.5　')
    bib=''
    for n,short in [(4,'G')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\termitem{',r'\notationitem{')) and 'lim:0:13.4.2' in l) or l.startswith((r'\newcommand{\termitem}',r'\newcommand{\notationitem}'))]
    assert len(index)==6 and toc.count(' & ')==2
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第 0 章　预备知识（续）}{第 13 节　同调代数中的射影极限}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、术语、目录和书目节选}
\noindent\textbf{原著记号与术语索引节选}\par
"""+'\n'.join(index)+r"""
\bigskip
\noindent\textbf{原著目录节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par
"""+bib+r"""
\endgroup
"""
