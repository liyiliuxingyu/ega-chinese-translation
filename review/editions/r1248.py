"""极化型与奇异点的方程。"""
from delta import apply


def revise(book):
    return apply(book, 'r1248')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{极化型与奇异点的方程}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += clip('% BEGIN continuations/v26_batch069.tex',r'\egas{16.5}{引理}') + r'\endgroup' + '\n'
    assert body.count(r'\cmt{L18-069-02}')==1 and body.count(r'\cmt{V26-Q003}')==1
    return body
