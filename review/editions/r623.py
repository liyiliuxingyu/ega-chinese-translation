"""EGA V-H, generic hyperplane sections, 2.1 to 2.7."""
from delta import apply


def revise(book):
    return apply(book,'r623')


def reader(book):
    a=book.index("\\egasection{§2\\quad 泛超平面截面",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch088.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==7
    assert body.count(r'\hypertarget{leaf:VH:F:')==2
    start=book.index('% BEGIN continuations/v18_batch088.tex')
    body=book[book.index(r'\begingroup',start):book.index(r'\par\bigskip',start)]+body

    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
