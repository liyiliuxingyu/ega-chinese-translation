"""超奇异零点的定义与作者勘误。"""
from delta import apply


def revise(book):
    return apply(book, 'r1196')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{超奇异零点的定义与作者勘误}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_early.tex','% EAR-P13') + r'\endgroup' + '\n'
    body += clip('% begin r598','% END continuations/v25_section17_64.tex')
    assert body.count(r'\cmt{V25-S009}')==1 and body.count(r'\cmt{V24-EAR007}')==1
    return body
