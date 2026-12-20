"""EGA V-H, linear subspaces, polarity, and the Grassmann functor."""
from delta import apply


def revise(book):
    return apply(book, 'r747')


def reader(book):
    a=book.index(r"% VH11b",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v19_section11.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
