"""EGA III.2, 6.4, local hyper-Tor in the affine case."""
from delta import apply


def revise(book):
    return apply(book, 'r158')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r158','% end r158')
    assert body.count(r'\egap{')==4 and body.count(r'\egas{')==2
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\tag{')==10 and body.count(r'\hypertarget{hypt:3:')==16
    assert body.count(r'\hypertarget{orig:III.2:')==2
    items=[part(k,'\n') for k in (r'$\mathfrak{T}or_n^{\OO_S}(\PP_\bullet,\mathscr Q_\bullet)$、',r'两个模层复形的局部超 Tor & \hyperlink{hypt:3:6.4.1}')]
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:14}{}
"""+body+r"""
\par\Needspace{9\baselineskip}
\bigskip
\noindent\textbf{本分册记号、术语索引节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
记号或术语 & 原著条目\\\midrule
"""+''.join(items)+r"""\bottomrule
\end{longtable}
"""
