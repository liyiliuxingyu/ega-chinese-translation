"""EGA V-H, ramification and supersingularity (8.7)."""
from delta import apply


def revise(book):
    return apply(book,'r691')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch105.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch105.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
