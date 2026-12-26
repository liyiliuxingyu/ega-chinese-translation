"""正交群与主齐性纤维丛。"""
from delta import apply


def revise(book):
    return apply(book, 'r1272')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章光滑二次型}{正交群与主齐性纤维丛}
"""
    body = pre + r'\renewcommand{\newscope}{V-Q}' + '\n'
    body += r"" + '\n'
    body += clip(r'% BEGIN continuations/v26_batch072.tex',r'% end r622')
    body += r"\endgroup" + '\n'
    assert body.count(r'\cmt{V26-Q012}') == 1
    assert body.count(r'\cmt{V26-072-04}') == 1
    return body
