"""EGA V-H. Collate the three dimensions and cancelled proof of 8.18, identify the reversed sheet, and test condition a on a quadric cone."""
from delta import apply


def revise(book):
    return apply(book, 'r1159')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_14_18.tex')
    end = book.index(r'% END continuations/v19_8_14_18.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
