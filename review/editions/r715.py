"""EGA V-H, irreducibility criterion and its proof (8.18)."""
from delta import apply


def revise(book):
    return apply(book,'r715')


def reader(book):
    a=book.index("% VH-818",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v19_8_14_18.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
