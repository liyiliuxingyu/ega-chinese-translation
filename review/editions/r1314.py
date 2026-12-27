"""格拉斯曼预概形与完全线性系。"""
from delta import apply


def revise(book):
    return apply(book, 'r1314')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{格拉斯曼预概形与完全线性系}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Grass{\operatorname{Grass}}\def\Div{\operatorname{Div}}\def\OO{\mathcal O}\def\FF{\mathcal F}\def\HH{\mathcal{H}\!om}\def\PP{\mathbf P}" + '\n'
    body += clip(r'% begin r645-83887',r'% end r645-83887')
    body += r"\endgroup" + '\n'
    body += r"\begingroup\def\newscope{V-D}\def\OO{\mathcal O}\def\LL{\mathcal L}\def\PP{\mathbf P}\def\Div{\operatorname{Div}}" + '\n'
    body += clip(r'% begin r645-84238',r'% end r645-84238')
    body += r'\endgroup' + '\n'
    return body
