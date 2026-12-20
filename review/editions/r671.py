"""EGA V-H, dimension of exceptional hyperplanes (8.1) and (8.2)."""
from delta import apply


def revise(book):
    return apply(book,'r671')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch100.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch100.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')==2


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
