"""EGA V-H. Artin neighbourhoods, cancelled dimension clauses and the degree of the finite étale boundary."""
from delta import apply


def revise(book):
    return apply(book, 'r1031')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_initial.tex')
    end = book.index(r'% END continuations/v21_section13_initial.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
