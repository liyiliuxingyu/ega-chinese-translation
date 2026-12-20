"""EGA V-H, geometric irreducibility and connectedness, constructible parameter loci."""
from delta import apply


def revise(book):
    return apply(book, 'r759')


def reader(book):
    a=book.index(r"% VH12:3-4",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"5.1中的那段议论照旧。",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
