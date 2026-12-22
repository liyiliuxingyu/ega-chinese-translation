"""EGA V-H. Check the overwritten words in Theorem 8.7 and prove the characteristic-two Pfaffian formulas for the first two rank conditions."""
from delta import apply


def revise(book):
    return apply(book, 'r1091')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch105.tex')
    end = book.index(r'% END continuations/v18_batch105.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
