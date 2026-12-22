"""EGA V-H. Differentials of conic projections, ramification above a prescribed point, and the three universal diagrams."""
from delta import apply


def revise(book):
    return apply(book, 'r1043')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_differential.tex')
    end = book.index(r'% END continuations/v22_section14_differential.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
