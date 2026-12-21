"""EGA V-H. Readings of struck clauses in 2.8-2.18, differential rank and smoothness of a generic section."""
from delta import apply


def revise(book):
    return apply(book, 'r983')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch089.tex')
    end = book.index(r'% END continuations/v18_batch090.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
