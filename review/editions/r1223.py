"""EGA V-H. Record a three-line pencil gloss beside (13.2), distinguish the two forms of the induction step, and test the common-neighbourhood hypothesis."""
from delta import apply


def revise(book):
    return apply(book, 'r1223')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_initial.tex')
    end = book.index('% V21-INI-P06:', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
