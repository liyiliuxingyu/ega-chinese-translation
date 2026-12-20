"""EGA V-H, Bertini with a specified point."""
from delta import apply


def revise(book):
    return apply(book, 'r795')


def reader(book):
    a=book.index(r"% BEGIN continuations/v21_section13_bertini.tex",book.index(r'\renewcommand{\newscope}{V-H}'))
    b=book.index(r"% END continuations/v21_section13_bertini.tex",a+1)
    body=book[a:b].strip()
    assert body.strip()
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000'+'\n'+body+'\n'
