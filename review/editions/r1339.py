"""EGA V-H. Collate the two states of the isolated point condition in 8.4 and the three blanks for intersections in 8.4.1. Test the strict bound and the use of geometric points."""
from delta import apply


def revise(book):
    return apply(book, 'r1339')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch102.tex')
    end = book.index(r'% END continuations/v18_batch102.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
