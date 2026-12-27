"""一次态射、射影丛的同构及射影群。"""
from delta import apply


def revise(book):
    return apply(book, 'r1288')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{一次态射、射影丛的同构及射影群}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}" + '\n'
    body += clip(r'\medskip\noindent\textbf{2）$\boldsymbol{n=1}$。}',r'\hypertarget{leaf:VL:F:120}')
    body += r"\endgroup" + '\n'
    assert body.count(r'\cmt{V27-074-05}') == 1
    assert body.count(r'\egas{1.6}') == 1
    assert body.count(r'\cmt{VL:1.9:projective}') == 1
    return body
