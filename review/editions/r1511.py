"""有支集上同调与射影对偶的取舍。"""
from delta import apply


def revise(book):
    return apply(book, 'r1511')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{编纂史资料}{有支集上同调与射影对偶的取舍}
"""
    body = pre + r'\renewcommand{\newscope}{V-NewEd}' + '\n'
    body += r"\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-1.2 1511',r'% end ihes-1.2 1511')
    body += r"\endgroup" + '\n'
    return body
