"""IV.3, 8.5.4 to 8.5.11, exactness and finitely presented quotients."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r416')


def reader(book):
    a = book.index('% begin r416')
    body = book[a:book.index('% end r416', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r416:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r416:four:') + '\n'
