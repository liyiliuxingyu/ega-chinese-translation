"""EGA V-H. Read 8.3 in the uncorrected typescript and in the two corrected copies. Determine the entire submodule of the first example supported at the embedded point."""
from delta import apply


def revise(book):
    return apply(book, 'r1335')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch101.tex')
    end = book.index(r'% END continuations/v18_batch101.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
