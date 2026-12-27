"""可逆模和射影丛态射的度数。"""
from delta import apply


def revise(book):
    return apply(book, 'r1286')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{可逆模和射影丛态射的度数}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}" + '\n'
    body += r'\noindent\textbf{前文所引公式（定理 1.1 的条件下）。}' + '\n'
    i = book.index(r'\label{eq:V-L:picbis}')
    body += book[book.rindex(r'\begin{equation}', 0, i):book.index(r'\end{equation}', i)] + r'\end{equation}' + '\n'
    body += clip(r'\medskip\noindent\textbf{可逆模的度数。}',r'% END continuations/v27_batch073.tex')
    assert body.count(r'\cmt{VL:deg:margin}') == 1
    assert body.count(r'\cmt{L18-073-11}') == 1
    return body
