"""EGA V-H. Compare the two numbers of the lemma, recover the literal capital K and the two typed inserts. Check the necessity of the dimension bound using a smooth plane conic in characteristic zero."""
from delta import apply


def revise(book):
    return apply(book, 'r1295')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch091.tex')
    end = book.index(r'% END continuations/v18_batch091.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
