"""EGA III.2, 6.5, local hyper-Tor in the general case."""
from delta import apply


def revise(book):
    return apply(book, 'r162')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r162','% end r162')
    assert body.count(r'\egap{')==6 and body.count(r'\egas{')==9
    assert body.count(r'\begin{proof}')==7 and body.count(r'\end{proof}')==7
    assert body.count(r'\tag{')==8 and body.count(r'\hypertarget{hypt:3:')==23
    assert body.count(r'\hypertarget{orig:III.2:')==5
    items=[part(k,'\n') for k in (r'$\mathfrak{T}or_n^{\OO_S}(\PP_\bullet,\mathscr Q_\bullet)$、',r'$\lTor_n^S(\F,\G)$ & \hyperlink{hypt:3:6.5.1}',r'$\mathfrak{T}or_q^S(\PP_\bullet^{(1)},\PP_\bullet^{(2)},\ldots,\PP_\bullet^{(m)})$ & \hyperlink{hypt:3:6.5.15}',r'上同调维数 $\leq n$ 的赋环空间 & \hyperlink{hypt:3:6.5.5}',r'上同调维数 $\leq n$ 的环层 & \hyperlink{hypt:3:6.5.5}')]
    bib=part(r'\bibitem[2]{b2}',r'\bibitem[3]{b3}').replace(r'\bibitem[2]{b2}',r'\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{4}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:16}{}
"""+body+r"""
\par\Needspace{14\baselineskip}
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
