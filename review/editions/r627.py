"""EGA V-H, local properties, 2.8 to 2.13."""
from delta import apply


def revise(book):
    return apply(book,'r627')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch089.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch089.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==6


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
