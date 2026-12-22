"""射影丛篇（4.4）的删文与有限维条件。"""
from delta import apply


def revise(book):
    return apply(book, 'r1060')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛篇}{除子集合与有限维条件}
"""
    body = pre + clip('% BEGIN continuations/v28_batch084.tex', '% begin r657-83967')
    body += clip('% begin r665-84022', r'\par\medskip\noindent\textbf{译者补证（从唯一性到下降）')
    body += r'\par\endgroup' + '\n'
    body += clip('% BEGIN continuations/v28_batch085.tex', '% END continuations/v28_batch085.tex')
    body = body.replace(r'\egas{4.4}{命题}', r'\egas{4.4}{命题}\hypertarget{r1060:row:4.4}{}')
    return body.replace(r'\hyperlink{new:V-L:4.4}', r'\hyperlink{r1060:row:4.4}')
