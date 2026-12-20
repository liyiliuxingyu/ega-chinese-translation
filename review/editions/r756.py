"""IV.3, 13.3.2-3, definition and branch criterion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r756')


def reader(book):
    a = book.index('% begin r756')
    body = book[a:book.index('% end r756', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r756:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{等维点、开性及分支判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r756:four:') + '\n'
