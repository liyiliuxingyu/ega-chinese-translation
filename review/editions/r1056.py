"""推论（4.2）、旧推论与跨页旁记的对读。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1056')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛篇}{满同态的类与完全线性系}
"""
    current = clip('% BEGIN continuations/v28_batch082.tex', '% END continuations/v28_batch082.tex')
    deleted = clip('% BEGIN continuations/v28_deleted_addenda.tex', r'\head{第三篇删划草稿补译')
    deleted += clip('% begin r645-84238', '% end r645-84238')
    current = current.replace(r'\egas{4.2}{推论}', r'\egas{4.2}{推论}\hypertarget{r1056:row:4.2}{}')
    current = current.replace(r'\begin{quote}', r'\Needspace{11\baselineskip}\begin{quote}')
    current = current.replace(r'\hypertarget{leaf:VL:F:140}', r'\Needspace{13\baselineskip}\hypertarget{leaf:VL:F:140}')
    body = pre + current + r'\clearpage' + '\n' + deleted + r'\par\endgroup'
    return body.replace(r'\hyperlink{new:V-L:4.2}', r'\hyperlink{r1056:row:4.2}')
