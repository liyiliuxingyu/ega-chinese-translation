"""EGA V-H. Compare the three French witnesses to the conic projection, the two arrows and the deleted notation. Give a projection without a global section."""
from delta import apply


def revise(book):
    return apply(book, 'r1239')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_geometry.tex')
    end = book.index(r'% END continuations/v22_section14_geometry.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
