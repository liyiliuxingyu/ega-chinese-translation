"""标准型引理、核上的二次型及作者添记。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1092')


def reader(book):
    a = book.index('% begin r618')
    b = book.index(r'\egas{16.12}{评注}', a)
    body = book[a:b].strip()
    assert body.count(r'\egas{') == 2 and body.count(r'\label{eq:V-Q:starstarstar}') == 1
    assert body.count(r'\begingroup') == body.count(r'\endgroup') == 1
    body = re.sub(r'\\egas\{(16\.11\.[12])\}\{[^{}]+\}',
                  lambda m: m[0] + r'\hypertarget{r1092:row:' + m[1] + '}{}', body)
    body = re.sub(r'\\hyperlink\{new:V-Q:(16\.11\.[12])\}',
                  lambda m: r'\hyperlink{r1092:row:' + m[1] + '}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-Q}
\markboth{第五章　光滑二次型}{标准型与极化核}
\source{法稿第 167 至 169 页，第 25 号稿第 181 至 183 面，合订英译第 82 至 84 页。自 16.11 的证明至 16.12 之前的按语}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}
""" + body + '\n' + r'\endgroup' + '\n'
