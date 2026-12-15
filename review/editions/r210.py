"""EGA III.2, 7.7.1 to 7.7.6, the exchange property."""
from delta import apply


def revise(book):
    return apply(book, 'r210')


def reader(book):
    i=book.index('% begin r210')
    body=book[i:book.index('% end r210',i)].strip()+'\n'
    assert body.count(r'\egap{')==4 and body.count(r'\egas{')==2
    assert body.count(r'\tag{')==10 and body.count(r'\hypertarget{cov:3:')==16
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\orig{')==1
    assert body.count(r'\begin{tikzcd}')==1
    assert body.count(r'\subsection{')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{6}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:65}{}%
"""+body
