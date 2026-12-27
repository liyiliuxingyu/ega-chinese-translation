"""EGA V-H. Read the original E in (4.2)(a), identify typed insertions, collate the two ranges in (4.3) and distinguish the effects of interchanging geometric integrality and irreducibility on every geometric fibre."""
from delta import apply


def revise(book):
    return apply(book, 'r1299')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch092.tex')
    end = book.index(r'% END continuations/v18_batch092.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
