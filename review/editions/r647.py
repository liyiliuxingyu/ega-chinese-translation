"""EGA V-H, Seidenberg type theorems."""
from delta import apply


def revise(book):
    return apply(book,'r647')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch094.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch094.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==1


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
