"""EGA V-H, reduced and normal sections (8.14-15)."""
from delta import apply


def revise(book):
    return apply(book,'r707')


def reader(book):
    a=book.index("% BEGIN continuations/v19_8_14_18.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% VH-816",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==2


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
