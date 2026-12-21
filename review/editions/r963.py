"""EGA V-H. The overwritten heading of 9.5, the moved alternatives in 9.3 and geometric integrality."""
from delta import apply


def revise(book):
    return apply(book, 'r963')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section9.tex')
    end = book.index(r'% END continuations/v19_section9.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
