"""EGA V-H. Conic projections, the functorial image, and sections of the projection away from its center."""
from delta import apply


def revise(book):
    return apply(book, 'r1035')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_geometry.tex')
    end = book.index(r'% END continuations/v22_section14_geometry.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
