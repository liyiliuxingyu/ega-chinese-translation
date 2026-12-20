"""EGA V-H, Veronese and ordinary singularities (9.1-2)."""
from delta import apply


def revise(book):
    return apply(book,'r723')


def reader(book):
    a=book.index("% BEGIN continuations/v19_section9.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% DOT_IMPORT 14 9.3_校订续译_工程",a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
