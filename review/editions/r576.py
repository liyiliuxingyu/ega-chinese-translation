"""IV.3, 11.2.9, statement and reductions I to IV."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r576')


def reader(book):
    a = book.index('% begin r576')
    body = book[a:book.index('% end r576', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r576:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{雷诺定理}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r576:four:') + '\n'
