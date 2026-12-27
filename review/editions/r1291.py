"""EGA V-H. Collate the marginal conditions, typed insertions, erased clauses and ranges in (2.14)-(2.18). Test both readings on an integral cusp times a line with a flat dominant projection."""
from delta import apply


def revise(book):
    return apply(book, 'r1291')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch090.tex')
    end = book.index(r'% END continuations/v18_batch090.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
