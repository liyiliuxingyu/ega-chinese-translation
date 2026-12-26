"""正交群的光滑性与平方根。"""
from delta import apply


def revise(book):
    return apply(book, 'r1276')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{正交群的光滑性与平方根}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\Spec{\operatorname{Spec}}" + '\n'
    body += clip(r'\egap{16.13}',r'% end r626')
    assert body.count(r'\cmt{V26-072-06}') == 1
    assert body.count(r'\cmt{V26-072-09}') == 1
    return body
