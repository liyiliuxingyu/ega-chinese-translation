"""奇异零点、行列式与补稿余法图。"""
from delta import apply


def revise(book):
    return apply(book, 'r1064')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{行列式截面与余法图}
"""
    body = pre + clip(r'\renewcommand{\newscope}{V-S}', r'\head{奇异零点与超奇异零点}')
    body += clip('% begin r586', '% end r586')
    body += r'\clearpage' + '\n' + clip('% begin r742', '% end r742')
    if body.count(r'\begin{tikzcd}') != 3 or body.count(r'\arrow[') != 27:
        raise ValueError("本段三图箭头数与原图不合")
    return body
