"""结构输运与逆像。"""
from delta import apply


def revise(book):
    return apply(book, 'r1260')


def reader(book):
    def clip(a, b):
        start = book.index(a,book.index("% BEGIN continuations/v26_batch071.tex"))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{结构输运与逆像}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\OO{\mathcal O}" + '\n'
    body += clip(r'为简便起见，置',r'% end r614')
    body += r"\endgroup" + '\n'
    assert body.count(r'\cmt{V26-Q008}') == 1
    assert body.count(r'\cmt{V26-071-06}') == 1
    assert body.count(r'\begin{tikzcd}') == 1
    return body
