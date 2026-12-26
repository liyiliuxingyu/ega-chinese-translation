"""EGA V-H. Recover the original T and both plus signs, distinguish closed from constructible, and test the transversal dimension bound using a purely inseparable map of lines."""
from delta import apply


def revise(book):
    return apply(book, 'r1255')


def reader(book):
    first = book.index(r'% BEGIN continuations/v23_section15_smoothness.tex')
    end = book.index(r'% END continuations/v23_section15_smoothness.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
