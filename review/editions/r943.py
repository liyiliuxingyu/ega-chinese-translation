"""EGA V-H. Deleted comment on an open set of hyperplanes at the end of 7.1."""
from delta import apply


def revise(book):
    return apply(book, 'r943')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch097.tex')
    end = book.index(r'% END continuations/v18_batch097.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
