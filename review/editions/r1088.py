"""同构的表出与覆盖条件。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1088')


def reader(book):
    a = book.index(r'\hypertarget{leaf:VQ:F:165}{}')
    b = book.index('% end r614', a)
    body = book[a:b].strip()
    assert body.count(r'\egas{') == 2 and body.count(r'\arrow[') == 4
    assert body.count(r'\tag{') == 2 and body.count(r'\label{eq:V-Q:star') == 2
    body = re.sub(r'\\egas\{(16\.1[01])\}\{[^{}]+\}',
                  lambda m: m[0] + r'\hypertarget{r1088:row:' + m[1] + '}{}', body)
    body = re.sub(r'\\hyperlink\{new:V-Q:(16\.1[01])\}',
                  lambda m: r'\hyperlink{r1088:row:' + m[1] + '}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-Q}
\markboth{第五章　光滑二次型}{同构空间和结构输运}
\source{法稿第 165 至 166 页及第 167 页第一行，第 25 号稿第 179 至 181 面，合订英译第 81 页推论起至第 82 页命题之后}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}
""" + body + '\n' + r'\endgroup' + '\n'
