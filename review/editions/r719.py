"""EGA V-H, geometrically irreducible sections in a linear system."""
from delta import apply


def revise(book):
    return apply(book,'r719')


def reader(book):
    a=book.index("% BEGIN continuations/v19_8_end.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v19_8_end.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\cmt{M19-8E')==12


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
