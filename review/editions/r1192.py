"""补稿所引的微分补遗。"""
from delta import apply


def revise(book):
    return apply(book, 'r1192')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{补稿所引的微分补遗}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += clip('% begin r742', '% end r742')
    if body.count(r'\begin{tikzcd}') != 1 or body.count(r'\arrow[') != 10:
        raise ValueError('补稿余法图应为一图十箭头')
    return body
