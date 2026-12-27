"""除子线性系、关联除子与几何纤维。"""
from delta import apply


def revise(book):
    return apply(book, 'r1300')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{除子线性系、关联除子与几何纤维}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}\def\pr{\operatorname{pr}}\def\Supp{\operatorname{Supp}}\def\Ass{\operatorname{Ass}}\def\PP{\mathbf P}\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}" + '\n'
    body += clip(r'% begin r621-83525',r'% END continuations/v28_batch078.tex')
    return body
