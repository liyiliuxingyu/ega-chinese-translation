"""EGA V-H, sections 4.4 and 5.1."""
from delta import apply


def revise(book):
    return apply(book,'r643')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch093.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch093.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
