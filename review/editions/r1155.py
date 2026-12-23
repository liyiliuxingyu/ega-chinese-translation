"""EGA V-H. Read the earlier codimension in 8.16, test the stronger bound by a contraction of a vertex section, and compare both handwritten forms of 8.17 c."""
from delta import apply


def revise(book):
    return apply(book, 'r1155')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_14_18.tex')
    end = book.index(r'% END continuations/v19_8_14_18.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
