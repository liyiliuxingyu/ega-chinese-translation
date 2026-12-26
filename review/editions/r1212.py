"""普通二次型增广及其秩式。"""
from delta import apply


def revise(book):
    return apply(book, 'r1212')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{普通二次型增广及其秩式}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_late.tex', '% V24-L-P011') + r'\endgroup' + '\n'
    assert body.count(r'\cmt{V24-LAT005}')==1 and body.count(r'\cmt{V24-LAT008}')==1
    return body
