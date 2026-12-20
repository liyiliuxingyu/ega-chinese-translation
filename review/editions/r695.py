"""EGA V-H, generic separability and the smooth locus of the dual (8.8 and 8.9)."""
from delta import apply


def revise(book):
    return apply(book,'r695')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch106.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch106.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==2


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
