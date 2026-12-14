"""EGA III.2, 6.10.1 to 6.10.6, local structure of cohomological functors."""
from delta import apply


def revise(book):
    return apply(book, 'r186')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r186','% end r186')
    assert body.count(r'\egap{')==0 and body.count(r'\egas{')==6
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{hypt:3:')==13
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\begin{tikzcd}')==3 and body.count(r'\arrow[')==12
    assert body.count(r'\subsection{')==1
    bib=part(r'\bibitem[2]{b2}',r'\bibitem[3]{b3}').replace(r'\bibitem[2]{b2}',r'\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{9}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:39}{}
"""+body+r"""
\par\Needspace{4\baselineskip}
\small\bigskip
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
