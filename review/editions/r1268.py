"""代数闭域上的标准型。"""
from delta import apply


def revise(book):
    return apply(book, 'r1268')


def reader(book):
    def clip(a, b):
        start = book.index(a,book.index("% BEGIN continuations/v26_batch071.tex"))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{代数闭域上的标准型}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\OO{\mathcal O}\def\Spec{\operatorname{Spec}}" + '\n'
    body += clip(r'还须证明 \hyperlink{new:V-Q:16.9}{16.9}',r'% end r618')
    assert body.count(r'\cmt{V26-Q011}') == 1
    return body
