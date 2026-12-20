"""EGA V-H, bitangent hyperplanes, the characteristic zero criterion and exceptions (8.10–8.12)."""
from delta import apply


def revise(book):
    return apply(book,'r699')


def reader(book):
    a=book.index("% BEGIN continuations/v18_batch107.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index("% END continuations/v18_batch107.tex",a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==3


    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+body+'\n'
