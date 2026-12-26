"""行列式与两个子模层的交。"""
from delta import apply


def revise(book):
    return apply(book, 'r1204')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{行列式与两个子模层的交}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_early.tex',r'\head{奇异零点与超奇异零点}')
    body += clip('% EAR-P20', '% EAR-P27') + r'\endgroup' + '\n'
    assert body.count(r'\cmt{V24-EAR021}')==1 and body.count(r'\cmt{V24-EAR027}')==1
    return body
