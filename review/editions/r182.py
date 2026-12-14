"""EGA III.2, 6.9.5 to 6.9.10, base change and fibres."""
from delta import apply


def revise(book):
    return apply(book, 'r182')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r182','% end r182')
    assert body.count(r'\egap{')==0 and body.count(r'\egas{')==6
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\tag{')==13 and body.count(r'\hypertarget{hypt:3:')==19
    assert body.count(r'\hypertarget{orig:III.2:')==3
    assert r'\begin{tikzcd}' not in body and body.count(r'\orig{')==1
    bib=part(r'\bibitem[2]{b2}',r'\bibitem[3]{b3}').replace(r'\bibitem[2]{b2}',r'\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{9}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:36}{}
"""+body+r"""
\par\Needspace{4\baselineskip}
\small\bigskip
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
