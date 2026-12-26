"""EGA V-H. Collate the suppressed index in the codimension convention, the two duals and the universal incidence equations with IHES 2.1.7. Compute the conormal module over any X."""
from delta import apply


def revise(book):
    return apply(book, 'r1187')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_opening.tex')
    end = book.index(r'% END continuations/v20_section12_opening.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
