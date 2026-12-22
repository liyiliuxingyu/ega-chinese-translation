"""1965 年 9 月 29 日信的两种法文影印、合订英本和刊本深度条件。"""
from delta import apply


def revise(book):
    return apply(book, 'r1036')


def reader(book):
    a = book.index('% BEGIN continuations/v28_batch086.tex')
    b = book.index('% END continuations/v28_batch086.tex', a)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
""" + book[a:b].replace(r'\par\medskip\noindent\textbf{译者复核。}',
                         r'\clearpage\noindent\textbf{译者复核。}')
