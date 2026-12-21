"""EGA V-H. The deleted Stein factor argument, its hypotheses, and multisections."""
from delta import apply


def revise(book):
    return apply(book, 'r947')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch098.tex')
    end = book.index(r'% END continuations/v18_batch099.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    cut = book.index(r'% BEGIN continuations/v18_batch099.tex', first)
    return head + '\n' + book[first:cut] + '\\clearpage\n' + book[cut:end]
