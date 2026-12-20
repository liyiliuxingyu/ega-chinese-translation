"""IV.3, 12.2.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r692')


def reader(book):
    a = book.index('% begin r692')
    body = book[a:book.index('% end r692', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r692:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{几何连通分支数与纤维的整体函数}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r692:four:') + '\n'
