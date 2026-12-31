"""丰沛性的判据，从（ii）到（iii）再到（i）。"""
from delta import apply


def revise(book):
    return apply(book, 'r1492')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{丰沛性的判据，从（ii）到（iii）再到（i）}
"""
    body = pre + r'\renewcommand{\newscope}{V-AmpleCrit}' + '\n'
    body += r"\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-6.7 1492',r'% end ihes-6.7 1492')
    body += r"\endgroup" + '\n'
    return body
