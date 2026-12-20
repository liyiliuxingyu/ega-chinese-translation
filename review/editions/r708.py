"""IV.3, 12.3.3.5 and 12.3.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r708')


def reader(book):
    a = book.index('% begin r708')
    body = book[a:book.index('% end r708', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r708:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{幂零理想与层 Ext、Tor 的消失}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r708:four:') + '\n'
