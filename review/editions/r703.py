"""EGA V-H, geometric regularity in codimension and exceptional hyperplanes (8.13)."""
from delta import apply


def revise(book):
    return apply(book,'r703')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch108.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch108.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
