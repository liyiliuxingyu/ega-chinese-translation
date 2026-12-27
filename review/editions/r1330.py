"""第 20 节第 10.9.1 条与刊本的深度条件。"""
from delta import apply


def revise(book):
    return apply(book, 'r1330')


def reader(book):
    a = book.index('% BEGIN continuations/v28_batch086.tex')
    b = book.index('% END continuations/v28_batch086.tex', a)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
""" + book[a:b]
