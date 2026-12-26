"""超奇异点集、分歧与余维上界。"""
from delta import apply


def revise(book):
    return apply(book, 'r1224')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{超奇异点集、分歧与余维上界}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% BEGIN continuations/v24_section16_late.tex', '% V24-L-P001')
    body += clip('% V24-L-P020', '% END continuations/v24_section16_late.tex')
    assert body.count(r'\cmt{V24-LAT022}')==1 and body.count(r'\cmt{V24-LAT027}')==1
    return body
