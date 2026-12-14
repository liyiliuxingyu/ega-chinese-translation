"""EGA III.1, pp. 160 to 167, in the order of the digital copy."""
from delta import apply


def revise(book):
    return apply(book,'r95')


def reader(book):
    start=book.index(r'\chapter{第三卷第一部分记号索引}')
    stop=book.index('% ---- END original_toc.tex ----',start)
    body=book[start:stop].strip()
    assert body.count(r'\notationitem{')==37 and body.count(r'\termitem{')==64
    assert body.count(r'\item \hypertarget{bib:III.1:')==3
    return r"""\let\cleardoublepage\clearpage
\backmatter
\raggedbottom
\interfootnotelinepenalty=10000
"""+body+'\n'
