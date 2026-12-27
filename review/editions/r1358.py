"""第五章前言草稿中的分工与结果归属。"""
from delta import apply


def revise(book):
    return apply(book, 'r1358')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章补充资料}{第五章前言草稿中的分工与结果归属}
"""
    body = pre + r'\renewcommand{\newscope}{V-Ed}' + '\n'
    body += r"\begingroup" + '\n'
    body += clip(r'% begin ihes-1.6 1358',r'% end ihes-1.6 1358')
    body += r"\endgroup" + '\n'
    return body
