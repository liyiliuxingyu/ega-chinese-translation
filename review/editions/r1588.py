"""（16.14）局部底的末句与有限覆盖的次数。"""
from delta import apply


def revise(book):
    return apply(book, 'r1588')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{（16.14）局部底的末句与有限覆盖的次数}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"\begingroup\def\rk{\operatorname{rk}}\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-3.3 1588',r'% end ihes-3.3 1588')
    body += clip(r'% begin ihes-3.3 1588b',r'% end ihes-3.3 1588b')
    body += r"\endgroup" + '\n'
    return body
