"""EGA V-H. Axioms for a family of sections. Corrected emphases, marginal readings, and a sufficient two-point criterion for geometric irreducibility."""
from delta import apply


def revise(book):
    return apply(book, 'r1059')


def reader(book):
    first = book.index(r'% BEGIN continuations/v23_section15_setup.tex')
    end = book.index(r'% END continuations/v23_section15_smoothness.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    cut = book.index(r'% BEGIN continuations/v23_section15_smoothness.tex', first)
    return head + '\n' + book[first:cut] + '\\clearpage\n' + book[cut:end]
