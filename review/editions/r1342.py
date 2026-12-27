"""同态的秩的变化与 Fitting 理想。"""
from delta import apply


def revise(book):
    return apply(book, 'r1342')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章所引另稿}{同态的秩的变化与 Fitting 理想}
"""
    body = pre + r'\renewcommand{\newscope}{V-R}' + '\n'
    body += r"\begingroup\def\OO{\mathscr O}\def\HH{\mathscr Hom}\def\PP{\mathbf P}\def\Fitt{\operatorname{Fitt}}\def\Im{\operatorname{Im}}\def\Coker{\operatorname{Coker}}" + '\n'
    body += clip(r'% begin rank-ms 1342',r'% end rank-ms 1342')
    body += r"\endgroup" + '\n'
    return body
