"""（9.5）两稿的条件和几何整性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1530')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章　超平面截面}{（9.5）两稿的条件和几何整性}
"""
    body = pre + r'\renewcommand{\newscope}{V-H}' + '\n'
    body += r"\begingroup\def\PD{P^\vee}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AAf{\mathbf A}\def\Sym{\operatorname{Sym}}\def\GL{\operatorname{GL}}\def\Tr{\operatorname{Tr}}\def\Res{\operatorname{Res}}\def\Spec{\operatorname{Spec}}\def\Chow{\operatorname{Chow}}\def\codim{\operatorname{codim}}\def\rk{\operatorname{rang}}" + '\n'
    body += clip(r'% begin ihes-2.1.5 1530',r'% end ihes-2.1.5 1530')
    body += r"\endgroup" + '\n'
    return body
