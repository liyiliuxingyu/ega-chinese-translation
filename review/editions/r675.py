"""EGA V-H, examples on Serre conditions (8.3)."""
from delta import apply


def revise(book):
    return apply(book,'r675')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch101.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch101.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
