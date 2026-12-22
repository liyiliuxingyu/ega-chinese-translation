"""EGA V-H. The deleted parenthesis at 5.1, the two field placeholders and the cokernel under arbitrary base change in 5.2."""
from delta import apply


def revise(book):
    return apply(book, 'r1075')


def reader(book):
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    start = book.index(r'% BEGIN continuations/v18_batch093.tex')
    s = book.index(r'\source{', start)
    a = book.index(r'\Needspace{11\baselineskip}\egasection{§5', s)
    b = book.index(r'\par\endgroup', a)
    c = book.index(r'\egap{5.2}', b)
    d = book.index(r'\egas{5.3}', c)
    return '\n'.join([head, book[start:s],
        r'\source{法稿第 20 页移至（5.1）的旧（4.5）及第 21 页。参照藏稿 25 第 22、23 面，藏稿 24 第 26 至 28 面及两排印英本第 15、16 页}',
        book[a:b], r'\Needspace{6\baselineskip}', book[c:d], r'\par\endgroup'])
