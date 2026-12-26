"""光滑型与可逆子模层。"""
from delta import apply


def revise(book):
    return apply(book, 'r1236')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{光滑型与可逆子模层}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v25_section17_65.tex','% END continuations/v25_section17_66.tex')
    assert body.count(r'\cmt{V25-S010}')==1 and body.count(r'\cmt{V25-S016}')==1
    return body
