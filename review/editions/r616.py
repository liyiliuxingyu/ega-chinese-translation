"""IV.3, 11.6.1 to 11.6.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r616')


def reader(book):
    a = book.index('% begin r616')
    body = book[a:book.index('% end r616', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r616:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{单支底上的平坦性下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r616:four:') + '\n'
