"""第四章第四分册勘误与增补清单三 A 部及 B 部第 1 至 19 项。"""
from delta import apply


def revise(book):
    return apply(book, 'r978')


def reader(book):
    intro = book.index('% BEGIN A.tex')
    first = book.index('% BEGIN A.tex', intro)
    end = book.index('\\Corr{20}', first)
    front = r"""
\let\cleardoublepage\clearpage
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
"""
    return front + book[first:end] + '\n\\endgroup\n'
