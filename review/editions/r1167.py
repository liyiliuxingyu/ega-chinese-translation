"""EGA V-H. Compare the two cancellations in 10.1. Exhibit a proper smooth surface whose bad sections form a punctured line, and determine the degree needed to avoid all rational points in a plane."""
from delta import apply


def revise(book):
    return apply(book, 'r1167')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section10.tex')
    end = book.index(r'% END continuations/v19_section10.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
