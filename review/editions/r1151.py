"""EGA V-H. Read the two cancelled alternatives in 8.14, correct a subscript in the abandoned hypothesis and check the role of both conditions."""
from delta import apply


def revise(book):
    return apply(book, 'r1151')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_14_18.tex')
    end = book.index(r'% END continuations/v19_8_14_18.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
