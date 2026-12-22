"""EGA V-H. The notation for linear sections and the Grassmann bundle of intermediate subspaces."""
from delta import apply


def revise(book):
    return apply(book, 'r1023')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_opening.tex')
    end = book.index(r'% END continuations/v20_section12_opening.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
