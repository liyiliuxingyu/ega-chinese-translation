"""IV.3, 14.3.5-7, the DVR criterion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r808')


def reader(book):
    a = book.index('% begin r808')
    body = book[a:book.index('% end r808', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r808:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{局部有限闭覆盖与离散赋值环判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r808:four:') + '\n'
