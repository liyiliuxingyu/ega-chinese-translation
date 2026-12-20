"""IV.3, 11.9.12 to 11.9.15."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r636')


def reader(book):
    a = book.index('% begin r636')
    body = book[a:book.index('% end r636', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r636:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{普遍分离族与幂零加厚}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r636:four:') + '\n'
