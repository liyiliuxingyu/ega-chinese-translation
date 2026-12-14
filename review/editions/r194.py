"""EGA III.2, 7.3, exactness criteria for homological functors."""
from delta import apply


def revise(book):
    return apply(book, 'r194')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r194','% end r194')
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==12
    assert body.count(r'\tag{')==8 and body.count(r'\hypertarget{cov:3:')==21
    assert body.count(r'\hypertarget{orig:III.2:')==5
    assert body.count(r'\begin{tikzcd}')==0
    assert body.count(r'\subsection{')==1
    a=r'\bibitem[6]{b6}'
    bib=part(a,r'\bibitem[7]{b7}').replace(a,r'\par\smallskip\noindent\textbf{T} [6] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{2}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:48}{}
"""+body+r"""
\par\Needspace{6\baselineskip}
\small
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
