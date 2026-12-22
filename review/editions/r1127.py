"""EGA V-H. Collate deleted readings in 5.5-7.1, including the old heading and its tentative number."""
from delta import apply


def revise(book):
    return apply(book, 'r1127')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch095.tex')
    end = book.index(r'% END continuations/v18_batch097.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
