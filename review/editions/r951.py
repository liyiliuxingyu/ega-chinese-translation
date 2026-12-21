"""EGA V-H. The crossed-out first version of 8.2. Dimension jumps for subsets."""
from delta import apply


def revise(book):
    return apply(book, 'r951')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch100.tex')
    end = book.index(r'% END continuations/v18_batch100.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
