"""线性系的成员和基准除子。"""
from delta import apply


def revise(book):
    return apply(book, 'r1326')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{线性系的成员和基准除子}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\Div{\operatorname{div}}\def\Ens{\operatorname{Ens}}\def\OO{\mathcal O}\def\KK{\mathcal K}\def\PP{\mathbf P}" + '\n'
    body += clip(r'% begin r669-84039',r'% end r669-84039')
    body += r"\endgroup" + '\n'
    return body
