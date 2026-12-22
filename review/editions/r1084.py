"""二次型的含量、修正判别式和光滑性。"""
from delta import apply
import re


def revise(book):
    return apply(book, 'r1084')


def reader(book):
    first = book.index(r'\hypertarget{leaf:VQ:E:79}{}')
    end = book.index(r'\hypertarget{leaf:VQ:F:165}{}', first)
    body = book[first:end].strip()
    if body.count(r'\egas{16.') != 6 or body.count(r'\egap{16.') != 1:
        raise ValueError('应为 16.3 至 16.9 七条')
    body = re.sub(r'\\ega(?:s\{(16\.[3-9])\}\{[^{}]+\}|p\{(16\.[3-9])\})',
                  lambda m: m[0] + r'\hypertarget{r1084:row:' + (m[1] or m[2]) + '}{}', body)
    body = re.sub(r'\\hyperlink\{new:V-Q:(16\.[3-9])\}',
                  lambda m: r'\hyperlink{r1084:row:' + m[1] + '}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-Q}
\markboth{第五章　光滑二次型}{含量与修正判别式}
\source{法稿第 162 页引理起至第 164 页末，第 25 号稿第 176 至 178 面，合订英译第 79 至 81 页定理末}
\begingroup
\def\Sym{\operatorname{Sym}}\def\rk{\operatorname{rk}}
""" + body + '\n' + r'\endgroup' + '\n'
