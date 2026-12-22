"""EGA V-H. Separate the overstrikes in the axiom and final letter, and disprove the global dimension bound over a smooth parameter space."""
from delta import apply


def revise(book):
    return apply(book, 'r1107')


def reader(book):
    first = book.index(r'% BEGIN continuations/v23_section15_setup.tex')
    end = book.index(r'% END continuations/v23_section15_smoothness.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
