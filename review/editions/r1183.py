"""EGA V-H. Check the incidence equivalence, the superseded heading and the variable-rank addition against the second witness. Exclude infinite-rank quotients by square-zero tests."""
from delta import apply


def revise(book):
    return apply(book, 'r1183')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section11.tex')
    end = book.index(r'% END continuations/v19_section11.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
