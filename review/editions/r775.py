"""EGA V-H, singular zeros and determinantal strata."""
from delta import apply


def revise(book):
    return apply(book, 'r775')


def reader(book):
    a=book.index(r"% VH12:rank",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v20_section12_degeneracy.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
