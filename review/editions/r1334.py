"""第一篇第七目和第十六目拟题的异文。"""
from delta import apply


def revise(book):
    return apply(book, 'r1334')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章来源补遗}{第一篇第七目和第十六目拟题的异文}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\newscope{V-L-source}" + '\n'
    body += clip(r'% begin r685-84166',r'% end r685-84166')
    body += r"\endgroup" + '\n'
    return body
