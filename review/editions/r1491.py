"""相伴的椭圆曲线丛与取商问题。"""
from delta import apply


def revise(book):
    return apply(book, 'r1491')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{相伴的椭圆曲线丛与取商问题}
"""
    body = pre + r'\renewcommand{\newscope}{V-CurveProj}' + '\n'
    body += r"\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-6.6 1491',r'% end ihes-6.6 1491')
    body += r"\endgroup" + '\n'
    return body
