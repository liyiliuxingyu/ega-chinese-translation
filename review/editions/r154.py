"""EGA III.2, 6.3, hyper-Tor of two complexes of modules."""
from delta import apply


def revise(book):
    return apply(book, 'r154')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r154','% end r154')
    assert body.count(r'\egap{')==3 and body.count(r'\egas{')==10
    assert body.count(r'\begin{proof}')==8 and body.count(r'\end{proof}')==8
    assert body.count(r'\tag{')==14 and body.count(r'\hypertarget{hypt:3:')==27
    assert body.count(r'\hypertarget{orig:III.2:')==5
    items=[part(k,'\n') for k in (r'$\bTor_n^A(P_\bullet,Q_\bullet)$ & \hyperlink{hypt:3:6.3.1}',r'两个 $A$-模复形的超 Tor & \hyperlink{hypt:3:6.3.1}')]
    bib=part(r'\bibitem[2]{b2}',r'\bibitem[3]{b3}').replace(r'\bibitem[2]{b2}',r'\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{2}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:9}{}
"""+body+r"""
\par\Needspace{13\baselineskip}
\bigskip
\noindent\textbf{本分册记号、术语索引节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
记号或术语 & 原著条目\\\midrule
"""+''.join(items)+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
