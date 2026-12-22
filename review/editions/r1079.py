"""EGA V-H. Two old references to Section 4, a cancelled heading in 7.1 and finite flat, possibly non-etale, multisections."""
from delta import apply


def revise(book):
    return apply(book, 'r1079')


def reader(book):
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    start = book.index(r'% BEGIN continuations/v18_batch097.tex')
    end = book.index(r'\par\medskip\noindent\textbf{译者补充。所需的最小覆盖次数。}', start)
    return '\n'.join([head, book[start:end], r'\par\endgroup'])
