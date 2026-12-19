"""EGA V-H, geometric properties, 2.14 to 2.18."""
from delta import apply


def revise(book):
    return apply(book,'r631')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch090.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch090.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==5


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
