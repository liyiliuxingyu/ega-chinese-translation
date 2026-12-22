"""EGA V-H. Distinguish the G and H overstrike, compare cancelled numbers and notation for the bad locus, and test the two base fields in (2.14)."""
from delta import apply


def revise(book):
    return apply(book, 'r1115')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch089.tex')
    end = book.index(r'% END continuations/v18_batch090.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
