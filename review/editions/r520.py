"""IV.3, 9.9.3 to 9.9.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r520')


def reader(book):
    a = book.index('% begin r520')
    body = book[a:book.index('% end r520', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r520:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-9}
\setcounter{chapter}{4}
\setcounter{section}{9}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{可构造性质}
""" + body.replace(r'\hyperlink{new:IV-9:', r'\hyperlink{r520:four:') + '\n'
