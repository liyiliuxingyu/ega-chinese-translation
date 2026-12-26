"""非横截点与横截正则浸入。"""
from delta import apply


def revise(book):
    return apply(book, 'r1228')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{非横截点与横截正则浸入}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_early.tex','% EAR-P05') + r'\endgroup' + '\n'
    body += clip('% begin r750', '% end r750')
    assert body.count(r'\cmt{V24-EAR006}')==1 and body.count(r'\cmt{V25-SUP021}')==1
    return body
