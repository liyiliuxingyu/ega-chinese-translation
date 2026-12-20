"""EGA V-H, proper sections and exceptional parameters (8.16-17)."""
from delta import apply


def revise(book):
    return apply(book,'r711')


def reader(book):
    a=book.index("% VH-816",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% VH-818",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==2


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
