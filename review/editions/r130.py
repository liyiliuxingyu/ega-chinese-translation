"""Limits of filtered-complex spectral sequences, 0 III 13.5."""
from delta import apply


def revise(book):
    return apply(book, 'r130')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{12\baselineskip}'+'\n'+r'\subsection{滤过复形谱序列的射影极限}',r'\subsection{函子相对于有限滤过对象的谱序列}')
    assert body.count(r'\egastatement{')==3 and body.count(r'\egapar{')==4
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\end{tikzcd}')==1
    assert body.count(r'\tag{')==5 and body.count(r'\hypertarget{lim:0:')==12
    assert body.count(r'\hypertarget{orig:III.1:')==2
    toc=part(r'\hspace*{1em}13.5　滤过复形谱序列的射影极限 &','\n')
    bib=''
    for n,short in [(2,'M')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    assert toc.count(' & ')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{13}
\setcounter{subsection}{4}
\markboth{第 0 章　预备知识（续）}{第 13 节　同调代数中的射影极限}
\hypertarget{orig:III.1:71}{}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{目录和书目节选}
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
