"""EGA III.2, 6.7.7 to 6.7.13, Künneth isomorphisms and functoriality."""
from delta import apply


def revise(book):
    return apply(book, 'r174')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r174','% end r174')
    assert body.count(r'\egap{')==2 and body.count(r'\egas{')==5
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\tag{')==8 and body.count(r'\hypertarget{hypt:3:')==15
    assert body.count(r'\hypertarget{orig:III.2:')==3
    assert body.count(r'\begin{tikzcd}')==2 and body.count(r'\arrow[')==8
    items=[part(k,'\n') for k in (r'$\mathfrak{T}or_n^S((f_i)_{i\in I};',r'Künneth 公式 & ')]
    bib=part(r'\bibitem[4]{b4}',r'\bibitem[5]{b5}').replace(r'\bibitem[4]{b4}',r'\noindent\textbf{G} [4] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{7}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:29}{}
"""+body+r"""
\par\Needspace{14\baselineskip}
\bigskip
\noindent\textbf{本分册记号、术语索引节选}\par
\small
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
记号或术语 & 原著条目\\\midrule
"""+''.join(items)+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
