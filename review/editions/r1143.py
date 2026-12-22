"""EGA V-H. Check the two notes on 9.2, the degree bounds in 9.3 and the earlier heading of the unfinished 9.5."""
from delta import apply


def revise(book):
    return apply(book, 'r1143')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section9.tex')
    end = book.index(r'% END continuations/v19_section9.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
