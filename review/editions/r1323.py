"""EGA V-H. Separate the version of 7.3 ending in (iv) from the later addition of (v). Read the short IHÉS marginal note and test the reference to IV 12.2.1 (xi) on geometrically reduced fibers."""
from delta import apply


def revise(book):
    return apply(book, 'r1323')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch098.tex')
    end = book.index(r'% END continuations/v18_batch098.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
