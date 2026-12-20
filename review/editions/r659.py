"""EGA V-H, construction of prescribed sections."""
from delta import apply


def revise(book):
    return apply(book,'r659')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch097.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch097.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
