"""严格秩层的余法模及作者留待验证的两个方块。"""
from delta import apply


def revise(book):
    return apply(book, 'r1354')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章所引另稿}{严格秩层的余法模及作者留待验证的两个方块}
"""
    body = pre + r'\renewcommand{\newscope}{V-R}' + '\n'
    body += r"\begingroup\def\OO{\mathscr O}\def\HH{\mathscr Hom}\def\PP{\mathbf P}\def\Fitt{\operatorname{Fitt}}\def\Im{\operatorname{Im}}\def\Coker{\operatorname{Coker}}" + '\n'
    body += clip(r'% begin rank-ms 1354',r'% end rank-ms 1354')
    body += r"\endgroup" + '\n'
    return body
