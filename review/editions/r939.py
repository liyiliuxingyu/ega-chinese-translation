"""EGA V-H. Deleted Proposition 4.6 and the passage moved to 5.1."""
from delta import apply


def revise(book):
    return apply(book, 'r939')


def reader(book):
    start = book.index(r'% BEGIN continuations/v18_batch093.tex')
    source = book.index(r'\source{', start)
    first = book.index(r'\subsection*{法稿第 20 页划去的旧命题', start)
    end = book.index(r'\par\medskip\noindent\textbf{译者举例。}', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    scope = (r'\source{法稿第 20 页旧（4.6）与改入（5.1）的旧（4.5），参校第 21 至 23 页，'
             r'馆藏第 25 号第 22 至 25 页、第 24 号第 26、27 页及两种排印英本第 15、16 页}')
    return '\n'.join([head, book[start:source], scope, book[first:end], r'\par\endgroup'])
