"""Hypercohomology of direct images, 0 III 12.4."""
from delta import apply


def revise(book):
    return apply(book, 'r118')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{12\baselineskip}'+'\n'+r'\subsection{直像函子的超上同调}','% ---- END c0_s12b')
    assert body.count(r'\egastatement{')==4 and body.count(r'\egapar{')==4
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\begin{tikzcd}')==0 and body.count(r'\end{tikzcd}')==0
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{coh:0:')==15
    assert body.count(r'\hypertarget{orig:III.1:')==2
    toc=part(r'\hspace*{1em}12.4　直像函子的超上同调 &','\n')
    bib=''
    for n,short in [(4,'G'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if (l.startswith(r'\notationitem{') and 'coh:0:12.4.' in l) or l.startswith(r'\newcommand{\notationitem}')]
    assert len(index)==3 and toc.count(' & ')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{12}
\setcounter{subsection}{3}
\markboth{第 0 章　预备知识（续）}{第 12 节　层上同调的补充知识}
\hypertarget{orig:III.1:62}{}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、目录和书目节选}
\noindent\textbf{原著记号索引节选}\par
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
