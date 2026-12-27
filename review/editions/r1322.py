"""无穷小扩张的旧节号与切空间。"""
from delta import apply


def revise(book):
    return apply(book, 'r1322')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{无穷小扩张的旧节号与切空间}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\Spec{\operatorname{Spec}}\def\Aut{\operatorname{Aut}}\def\Div{\operatorname{Div}}\def\OO{\mathcal O}\def\PP{\mathbf P}\def\m{\mathfrak m}\def\Hom{\operatorname{Hom}}" + '\n'
    body += clip(r'% begin r661-83995',r'% end r661-83995')
    body += r"\endgroup" + '\n'
    return body
