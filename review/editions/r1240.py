"""初等奇点与方程的一次项。"""
from delta import apply


def revise(book):
    return apply(book, 'r1240')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{初等奇点与方程的一次项}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% begin r602', '% end r602')
    assert body.count(r'\cmt{V25-S017}')==1 and body.count(r'\cmt{V25-S023}')==1
    return body
