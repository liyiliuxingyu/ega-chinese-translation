"""有效相对除子和可逆商的对偶。"""
from delta import apply


def revise(book):
    return apply(book, 'r1290')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{有效相对除子和可逆商的对偶}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}" + '\n'
    body += clip(r'\hypertarget{leaf:VL:F:120}',r'% END continuations/v27_batch074.tex')
    assert body.count(r'\cmt{V27-L010}') == 1
    assert body.count(r'\label{eq:V-L:push}') == 1
    assert body.count(r'\egas{2.4}') == 1
    return body
