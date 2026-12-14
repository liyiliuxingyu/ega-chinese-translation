"""Mittag-Leffler and inverse limits, 0 III 13.1-13.2."""
from delta import apply


def revise(book):
    return apply(book, 'r122')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{14\baselineskip}'+'\n'+r'\section{同调代数中的射影极限}',r'\subsection{应用：层的射影极限的上同调}')
    assert body.count(r'\egastatement{')==5 and body.count(r'\egapar{')==2
    assert body.count(r'\begin{proof}')==3 and body.count(r'\end{proof}')==3
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\end{tikzcd}')==1
    assert body.count(r'\tag{')==4 and body.count(r'\hypertarget{lim:0:')==13
    assert body.count(r'\hypertarget{orig:III.1:')==3
    toc=part(r'\leavevmode\hypertarget{orig:III.1:166}{}',r'\hspace*{1em}13.3　')
    note=part(r'\typo{$0_{\mathrm{III}}$，\hyperlink{lim:0:13.2.4}','\n')
    note=note.replace(r'\typo{',r'\textbf{').replace(r'}{\hypertarget{',r'}\quad{\hypertarget{')
    bib=''
    for n,short in [(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    bib+=part(r'\item \hypertarget{bib:III.1:28}','\n').replace(r'\item ',r'\par\smallskip\noindent [28] ')
    index=[l for l in book.splitlines() if (l.startswith(r'\termitem{') and 'lim:0:13.1.' in l) or l.startswith(r'\newcommand{\termitem}')]
    assert len(index)==3 and toc.count(' & ')==3
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{12}
\setcounter{subsection}{0}
\markboth{第 0 章　预备知识（续）}{第 13 节　同调代数中的射影极限}
\hypertarget{orig:III.1:64}{}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{原著勘误、术语、目录和书目节选}
\noindent\textbf{第三卷第二分册《勘误与增补（清单二）》A 节选}\par
\smallskip\noindent
"""+note+r"""
\par\bigskip
\noindent\textbf{原著术语索引节选}\par
"""+'\n'.join(index)+r"""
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
