"""EGA V-H, Seidenberg type theorems."""
from delta import apply


def revise(book):
    return apply(book,'r651')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch095.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch095.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==3 and not body.count(r'\egap{')


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
