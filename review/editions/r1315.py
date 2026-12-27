"""EGA V-H. Read both stages of the properness hypothesis and the unfilled comparisons in 6.1. Prove an exact connectedness criterion for the omitted case of an irreducible source with curve image."""
from delta import apply


def revise(book):
    return apply(book, 'r1315')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch096.tex')
    end = book.index(r'% END continuations/v18_batch096.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
