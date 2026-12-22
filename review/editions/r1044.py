"""射影标架引理。旧法稿第 142 页与第 25 号稿第 129 面全页对读。"""
from delta import apply


def revise(book):
    return apply(book, 'r1044')


def reader(book):
    a = book.index('% BEGIN continuations/v28_batch083.tex')
    b = book.index('% END continuations/v28_batch083.tex', a)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
""" + book[a:b].replace('既然如此，为证明 b）', r'\clearpage 既然如此，为证明 b）'
                 ).replace('在底上局部选取坐标，令', r'\clearpage 在底上局部选取坐标，令'
                 ).replace(r'\Needspace{6\baselineskip}\noindent 为证明 b）',
                         r'\clearpage\noindent 为证明 b）')
