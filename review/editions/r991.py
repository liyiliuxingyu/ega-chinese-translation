"""EGA V-H. The discarded statements around 4.4 and 5.6, flatness versus regularity and descent of bad hyperplanes."""
from delta import apply


def revise(book):
    return apply(book, 'r991')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch093.tex')
    end = book.index(r'% END continuations/v18_batch095.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
