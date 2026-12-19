"""IV.3, 8.6 and 8.7, subschemes and criteria for reducedness and integrality."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r420')


def reader(book):
    a = book.index('% begin r420')
    body = book[a:book.index('% end r420', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r420:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r420:four:') + '\n'
