"""IV.3, 11.2.9, steps V and VI, through 11.2.10."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r580')


def reader(book):
    a = book.index('% begin r580')
    body = book[a:book.index('% end r580', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r580:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{雷诺定理（续）}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r580:four:') + '\n'
