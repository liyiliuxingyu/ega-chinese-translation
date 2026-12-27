"""EGA V-H. Check the two thresholds in Corollary 4.4, the typescript reading of Proposition 4.6, and the restoration of 4.5 as 5.1. Prove necessity as well as sufficiency of the corrected condition for general sections."""
from delta import apply


def revise(book):
    return apply(book, 'r1303')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch093.tex')
    end = book.index(r'% END continuations/v18_batch093.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
