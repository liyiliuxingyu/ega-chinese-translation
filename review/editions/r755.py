"""EGA V-H, generic sections in higher codimension, local properties."""
from delta import apply


def revise(book):
    return apply(book, 'r755')


def reader(book):
    a=book.index(r"% BEGIN continuations/v20_section12_extensions.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"对于3.1，可以在假设",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
