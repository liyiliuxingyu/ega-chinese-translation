"""EGA V-H. Overstruck hypotheses, tangent sections of a quadric, and the component count for a one-dimensional projected image."""
from delta import apply


def revise(book):
    return apply(book, 'r1011')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_14_18.tex')
    end = book.index(r'% END continuations/v19_8_end.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    cut = book.index(r'% BEGIN continuations/v19_8_end.tex', first)
    return head + '\n' + book[first:cut] + '\\clearpage\n' + book[cut:end]
