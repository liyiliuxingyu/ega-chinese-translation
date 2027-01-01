"""相异的切线与剩余域的可分性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1556')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{相异的切线与剩余域的可分性}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += r"\begingroup\def\m{\mathfrak m}\def\gr{\operatorname{gr}}\def\Pp{\mathscr P}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-3.3 1556',r'% end ihes-3.3 1556')
    body += clip(r'% begin 1556 check',r'% end 1556 check')
    body += r"\endgroup" + '\n'
    return body
