"""EGA V-H. Earlier non-containment clause in 6.1, sharp dimension bound and closed points of prescribed degrees."""
from delta import apply


def revise(book):
    return apply(book, 'r995')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch096.tex')
    end = book.index(r'% END continuations/v18_batch097.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
