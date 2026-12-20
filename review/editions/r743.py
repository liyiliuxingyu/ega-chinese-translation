"""EGA V-H, Grassmann preschemes and the Pluecker construction."""
from delta import apply


def revise(book):
    return apply(book, 'r743')


def reader(book):
    a=book.index(r"% BEGIN continuations/v19_section11.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"$\operatorname{Grass}_n(E)$ 的一个 $S$-值点，即",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
