"""IV.3, 12.2.3 vi."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r688')


def reader(book):
    a = book.index('% begin r688')
    body = book[a:book.index('% end r688', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r688:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{满支集、普遍开性与总重数}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r688:four:') + '\n'
