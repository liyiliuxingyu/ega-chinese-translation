"""余法层的局部生成与二次判据的秩界。"""
from delta import apply


def revise(book):
    return apply(book, 'r1232')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{余法层的局部生成与二次判据的秩界}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% begin r746', '% end r746')
    assert body.count(r'\cmt{V25-SUP009}')==1 and body.count(r'\cmt{V25-SUP012}')==1
    return body
