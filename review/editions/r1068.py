"""奇异集前稿与补稿。前稿第十四至十七页，补稿第三至六页。"""
from delta import apply


def revise(book):
    return apply(book, 'r1068')


def reader(book):
    def clip(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].rstrip() + '\n'

    pre = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章奇异零点笔记}{二次项与三个子预概形}
"""
    body = pre + r'\renewcommand{\newscope}{V-S}' + '\n'
    body += r"""\begingroup
\def\Sym{\operatorname{Sym}}
\def\gr{\operatorname{gr}}
\def\Oa{\OO}
\def\Pp{\mathscr P}
\def\Tt{\mathscr T}
\def\im{\operatorname{im}}
\def\m{\mathfrak m}
\def\n{\mathfrak n}
"""
    body += clip('% begin r594', '% end r594')
    body += r'\par\medskip\Needspace{9\baselineskip}' + '\n'
    body += clip('% begin r746', '% end r746')
    body += clip('% begin r750', r'\Needspace{6\baselineskip}').replace(
        '第 171 页末段至第 173 页，左下 170 至 172，补稿第 5 页末至第 7 页',
        '本次节录第 171 页末段至第 172 页，左下 170 至 171，补稿第 5 页末至第 6 页')
    body += r'\endgroup' + '\n'
    if body.count(r'\ednote{') != 5 or body.count(r'\footnote{') != 1:
        raise ValueError('须保留五条英译者注和一条作者原注')
    return body
