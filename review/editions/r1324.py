"""线性系的子函子及参数丛的下降。"""
from delta import apply


def revise(book):
    return apply(book, 'r1324')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{线性系的子函子及参数丛的下降}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\Spec{\operatorname{Spec}}\def\Aut{\operatorname{Aut}}\def\Div{\operatorname{Div}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\m{\mathfrak m}\def\Hom{\operatorname{Hom}}" + '\n'
    body += clip(r'% begin r665-84022',r'% end r665-84022')
    body += r"\endgroup" + '\n'
    return body
