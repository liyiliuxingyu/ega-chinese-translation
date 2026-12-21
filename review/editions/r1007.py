"""EGA V-H. A marginal note on ruled varieties, the sign in 8.13, and a nonclosed exceptional locus."""
from delta import apply


def revise(book):
    return apply(book, 'r1007')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch107.tex')
    end = book.index(r'% END continuations/v18_batch108.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
