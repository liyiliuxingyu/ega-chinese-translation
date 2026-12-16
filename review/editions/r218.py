"""EGA III.2, 7.8.1 to 7.8.10, cohomological flatness."""
from delta import apply


def revise(book):
    return apply(book, 'r218')


def reader(book):
    i=book.index('% begin r218')
    body=book[i:book.index('% end r218',i)].strip()+'\n'
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==10
    assert body.count(r'\tag{')==3 and body.count(r'\hypertarget{cov:3:')==14
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\footnote{')==3 and body.count(r'\orig{')==0
    assert body.count(r'\subsection{')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{7}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:72}{}%
"""+body
