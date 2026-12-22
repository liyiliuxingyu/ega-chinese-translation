"""EGA V-H. Generic projections, bounds on the dimensions of the fibers, and the Cohen-Macaulay case."""
from delta import apply


def revise(book):
    return apply(book, 'r1039')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_fibers.tex')
    end = book.index(r'% END continuations/v22_section14_fibers.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
