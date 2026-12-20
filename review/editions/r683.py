"""EGA V-H, unshifted Serre parameter criterion (8.5) and (8.6)."""
from delta import apply


def revise(book):
    return apply(book,'r683')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch103.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch103.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==body.count(r'\egap{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
