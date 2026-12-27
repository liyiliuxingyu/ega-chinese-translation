"""推论（3.5）的析因假设与关联可逆模。"""
from delta import apply


def revise(book):
    return apply(book, 'r1308')


def reader(book):
    def clip(a, b):
        start = book.index(a, book.index(r'\renewcommand{\newscope}{V-L}'))
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛笔记}{推论（3.5）的析因假设与关联可逆模}
"""
    body = pre + r'\renewcommand{\newscope}{V-L}' + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}\def\pr{\operatorname{pr}}\def\Supp{\operatorname{Supp}}\def\Ass{\operatorname{Ass}}\def\PP{\mathbf P}\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}\def\depth{\operatorname{depth}}\def\FF{\mathcal F}\def\JJ{\mathcal J}" + '\n'
    body += clip(r'% begin r633-83768',r'% end r633-83768')
    body += r"\endgroup" + '\n'
    body += r"\begingroup\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}\def\pr{\operatorname{pr}}\def\Supp{\operatorname{Supp}}\def\Ass{\operatorname{Ass}}\def\PP{\mathbf P}\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}\def\depth{\operatorname{depth}}\def\FF{\mathcal F}\def\JJ{\mathcal J}\def\newscope{V-D}\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}" + '\n'
    body += clip(r'% begin r633-84216',r'% end r633-84216')
    body += r'\endgroup' + '\n'
    return body
