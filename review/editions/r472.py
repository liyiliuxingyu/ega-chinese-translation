"""IV.3, 9.1 principle of finite extension and applications."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r472')


def reader(book):
    a = book.index('% begin r472')
    body = book[a:book.index('% end r472', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r472:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-9}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{可构造性质}
""" + body.replace(r'\hyperlink{new:IV-9:', r'\hyperlink{r472:four:') + '\n'
