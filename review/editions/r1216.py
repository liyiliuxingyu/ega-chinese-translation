"""增广的二次关系与普通二次奇点。"""
from delta import apply


def revise(book):
    return apply(book, 'r1216')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{增广的二次关系与普通二次奇点}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_late.tex', '% V24-L-P001')
    body += clip('% V24-L-P011', '% begin r594') + r'\endgroup' + '\n'
    assert body.count(r'\cmt{V24-LAT010}')==1 and body.count(r'\cmt{V24-LAT034}')==1
    return body
