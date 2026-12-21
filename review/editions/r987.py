"""EGA V-H. The earlier 2.8, chain criterion over a geometric point and withdrawn alternatives of 4.2."""
from delta import apply


def revise(book):
    return apply(book, 'r987')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch091.tex')
    end = book.index(r'% END continuations/v18_batch092.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    cut = book.index(r'% BEGIN continuations/v18_batch092.tex', first)
    return head + '\n' + book[first:cut] + '\\clearpage\n' + book[cut:end]
