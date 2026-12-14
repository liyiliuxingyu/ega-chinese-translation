"""EGA III.2, 7.5, exactness over a noetherian local ring."""
from delta import apply


def revise(book):
    return apply(book, 'r202')


def reader(book):
    i=book.index('% begin r202')
    body=book[i:book.index('% end r202',i)].strip()+'\n'
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==6
    assert body.count(r'\tag{')==1 and body.count(r'\hypertarget{cov:3:')==8
    assert body.count(r'\hypertarget{orig:III.2:')==3
    assert body.count(r'\begin{tikzcd}')==0
    assert body.count(r'\subsection{')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{4}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
"""+body
