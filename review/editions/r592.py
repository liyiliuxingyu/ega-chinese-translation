"""IV.3, 11.3.10 to 11.3.12."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r592')


def reader(book):
    a = book.index('% begin r592')
    body = book[a:book.index('% end r592', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r592:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{逐纤维平坦性判据}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r592:four:') + '\n'
