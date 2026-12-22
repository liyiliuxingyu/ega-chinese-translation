"""EGA V-H. Overtyped letters and obsolete references in 8.1-8.2. The geometry of a possible inclusion in the cancelled corollary."""
from delta import apply


def revise(book):
    return apply(book, 'r1087')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch100.tex')
    end = book.index(r'% END continuations/v18_batch100.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
