"""EGA V-H. Recover the typed 2 in the change of bound for 4.3 and the gap in 3.3. Prove the reverse implication for the geometric connectivity index under the stated dimension bounds."""
from delta import apply


def revise(book):
    return apply(book, 'r1195')


def reader(book):
    first = book.index('% VH12:3-4')
    end = book.index('% VH12:5', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
