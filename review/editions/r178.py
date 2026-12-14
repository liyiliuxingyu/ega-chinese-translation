"""EGA III.2, 6.8.1 to 6.9.4, associativity and change of base."""
from delta import apply


def revise(book):
    return apply(book, 'r178')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r178','% end r178')
    assert body.count(r'\egap{')==2 and body.count(r'\egas{')==5
    assert body.count(r'\begin{proof}')==3 and body.count(r'\end{proof}')==3
    assert body.count(r'\tag{')==1 and body.count(r'\hypertarget{hypt:3:')==8
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\subsection{')==2 and r'\begin{tikzcd}' not in body
    items=[part(k,'\n') for k in ('6.8．整体超 Tor 的结合性谱序列 & ', '6.9．整体超 Tor 中的基变换谱序列 & ')]
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{7}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:32}{}
"""+body+r"""
\par\Needspace{14\baselineskip}
\bigskip
\noindent\textbf{本分册目录节选}\par
\small
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
小节 & 本册页码\\\midrule
"""+''.join(items)+r"""\bottomrule
\end{longtable}
"""
