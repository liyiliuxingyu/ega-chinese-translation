"""标准型与覆盖。"""
from delta import apply


def revise(book):
    return apply(book, 'r1256')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{标准型与覆盖}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}" + '\n'
    body += clip(r'\egas{16.9}{定理}',r'为简便起见，置')
    body += r"\endgroup" + '\n'
    assert body.count(r'\cmt{V26-Q007}') == 1
    assert body.count(r'\cmt{V26-071-04}') == 1
    return body
