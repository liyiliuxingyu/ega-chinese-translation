"""完全线性系的跨页手批与截面正则性的检验。"""
from delta import apply


def revise(book):
    return apply(book, 'r1340')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章第三篇删稿}{完全线性系的跨页手批与截面正则性的检验}
"""
    body = pre + r'\renewcommand{\newscope}{V-D}' + '\n'
    body += r"\begingroup\def\newscope{V-D}\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}\def\PP{\mathbf P}\def\Div{\operatorname{Div}}\def\Sym{\operatorname{Sym}}\def\pr{\operatorname{pr}}\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}" + '\n'
    body += clip(r'% begin r645-84238',r'% end r645-84238')
    body += r"\endgroup" + '\n'
    return body
