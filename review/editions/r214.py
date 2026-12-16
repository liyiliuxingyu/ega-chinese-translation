"""EGA III.2, 7.7.7 to 7.7.12, the exchange property."""
from delta import apply


def revise(book):
    return apply(book, 'r214')


def reader(book):
    i=book.index('% begin r214')
    body=book[i:book.index('% end r214',i)].strip()+'\n'
    assert body.count(r'\egap{')==0 and body.count(r'\egas{')==6
    assert body.count(r'\tag{')==5 and body.count(r'\hypertarget{cov:3:')==11
    assert body.count(r'\hypertarget{orig:III.2:')==3
    assert body.count(r'\orig{')==0
    assert body.count(r'\begin{tikzcd}')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{7}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:69}{}%
\subsection*{7.7\quad 对固有态射的应用　I．交换性质（续）}
\src{\hyperlink{orig:III.2:69}{69} 至 \hyperlink{orig:III.2:72}{72}}
"""+body
