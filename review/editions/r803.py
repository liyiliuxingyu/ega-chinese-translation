"""EGA V-H, Conic projections, centre and incidence."""
from delta import apply


def revise(book):
    return apply(book, 'r803')


def reader(book):
    a=book.index(r"% BEGIN continuations/v22_section14_geometry.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v22_section14_geometry.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
