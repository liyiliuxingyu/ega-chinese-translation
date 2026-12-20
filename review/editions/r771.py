"""EGA V-H, the proposed exercise on codimensions, depth and Serre conditions."""
from delta import apply


def revise(book):
    return apply(book, 'r771')


def reader(book):
    a=book.index(r"% VH12:8.4-8.6",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"\subsec{奇异零点与交维数的过滤}",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
