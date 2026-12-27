"""推论 1.5 的旁引及 1.4 的变式。"""
from delta import apply


def revise(book):
    return apply(book, 'r1284')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{推论 1.5 的旁引及 1.4 的变式}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}" + '\n'
    body += clip(r'\hypertarget{leaf:VL:F:155}',r'\medskip\noindent\textbf{可逆模的度数。}')
    body += r"\endgroup" + '\n'
    assert body.count(r'\cmt{V27-073-03}') == 1
    assert body.count(r'\cmt{VL:1.5:ih5}') == 1
    return body
