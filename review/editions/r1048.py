"""推论（3.5）与同叶下半的删稿分列，并保留两处互引。"""
from delta import apply


def revise(book):
    return apply(book, 'r1048')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛篇}{可逆模的延拓}
"""
    current = clip('% BEGIN continuations/v28_batch081.tex', '% end r633-83768')
    deleted = clip('% BEGIN continuations/v28_deleted_addenda.tex', r'\head{第三篇删划草稿补译')
    deleted += clip('% begin r633-84216', '% end r633-84216')
    deleted = deleted.replace(r'\par\medskip\noindent\textbf{译者补例。}', r'\clearpage\noindent\textbf{译者补例。}')
    return pre + current + r'\par\endgroup' + '\n' + deleted + r'\par\endgroup'
