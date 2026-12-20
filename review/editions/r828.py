"""IV.3, 14.4.1.1-2, geometric unibranchness and integral extensions."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r828')


def reader(book):
    a = book.index('% begin r828')
    body = book[a:book.index('% end r828', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r828:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{几何单支点与整扩张的局部谱}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r828:four:') + '\n'
