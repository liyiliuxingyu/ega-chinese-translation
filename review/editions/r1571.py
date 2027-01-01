"""结构输运、对标准型求值与星号态射的微分。"""
from delta import apply


def revise(book):
    return apply(book, 'r1571')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{结构输运、对标准型求值与星号态射的微分}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\rk{\operatorname{rk}}\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-3.3 1571',r'% end ihes-3.3 1571')
    body += r"\endgroup" + '\n'
    return body
