"""EGA V-H, arbitrary linear sections, connectedness, multisections and excess dimension."""
from delta import apply


def revise(book):
    return apply(book, 'r767')


def reader(book):
    a=book.index(r"% BEGIN continuations/v20_section12_degeneracy.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"我把这个大概还须多费一点心思的练习留给你",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
