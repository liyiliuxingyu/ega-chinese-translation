"""EGA III.2, 7.6, descent of exactness and semicontinuity."""
from delta import apply


def revise(book):
    return apply(book, 'r206')


def reader(book):
    i=book.index('% begin r206')
    body=book[i:book.index('% end r206',i)].strip()+'\n'
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==11
    assert body.count(r'\tag{')==18 and body.count(r'\hypertarget{cov:3:')==30
    assert body.count(r'\hypertarget{orig:III.2:')==5
    assert body.count(r'\orig{')==1
    assert body.count(r'\begin{tikzcd}')==0
    assert body.count(r'\subsection{')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{5}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:60}{}%
"""+body
