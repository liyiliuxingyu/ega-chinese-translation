"""EGA V-H. Check the page reference and crossed-out passage on 8.7(c). Exhibit a full divisorial family of regular sections failing S_1 at the boundary in the exercise on 8.4-8.6."""
from delta import apply


def revise(book):
    return apply(book, 'r1207')


def reader(book):
    first = book.index('% VH12:8.4-8.6')
    end = book.index('% VH12:rank', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
