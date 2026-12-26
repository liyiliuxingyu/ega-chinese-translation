"""奇秩的修正判别式。"""
from delta import apply


def revise(book):
    return apply(book, 'r1252')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{奇秩的修正判别式}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r'\begingroup\def\Sym{\operatorname{Sym}}' + '\n'
    body += clip(r'\egas{16.5}{引理}','% END continuations/v26_batch070.tex')
    assert body.count(r'\cmt{L18-070-04}')==1 and body.count(r'\cmt{V26-Q006}')==1
    return body
