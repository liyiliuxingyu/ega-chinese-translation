"""EGA V-H. The deleted example, the two lines of the insertion in 13.4 and a criterion for sections through the span of a Veronese subspace."""
from delta import apply


def revise(book):
    return apply(book, 'r971')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_bertini.tex')
    end = book.index(r'% END continuations/v21_section13_remarks.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
