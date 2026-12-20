"""EGA V-H, Axioms for smooth generic sections and final recommendations."""
from delta import apply


def revise(book):
    return apply(book, 'r819')


def reader(book):
    a=book.index(r"% BEGIN continuations/v23_section15_smoothness.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v23_section15_smoothness.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
