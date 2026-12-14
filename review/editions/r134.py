"""Spectral sequence for a finite filtration, 0 III 13.6."""
from delta import apply


def revise(book):
    return apply(book, 'r134')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{12\baselineskip}'+'\n'+r'\subsection{函子相对于有限滤过对象的谱序列}',r'% ---- END c0_s13b.tex ----')
    assert body.count(r'\egastatement{')==2 and body.count(r'\egapar{')==4
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\begin{tikzcd}')==3 and body.count(r'\end{tikzcd}')==3
    assert body.count(r'\tag{')==3 and body.count(r'\hypertarget{lim:0:')==9
    assert body.count(r'\hypertarget{orig:III.1:')==2
    toc=part(r'\hspace*{1em}13.6　函子相对于有限滤过对象的谱序列 &','\n')
    bib=''
    for n,short in [(2,'M')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if ((r'\termitem{' in l or r'\notationitem{' in l) and 'lim:0:13.6.' in l) or l.startswith((r'\newcommand{\termitem}',r'\newcommand{\notationitem}'))]
    assert len(index)==5 and toc.count(' & ')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{13}
\setcounter{subsection}{5}
\markboth{第 0 章　预备知识（续）}{第 13 节　同调代数中的射影极限}
\hypertarget{orig:III.1:73}{}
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
