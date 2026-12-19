"""IV.3, 8.8.2.4 to 8.8.3, descent of schemes and finite limits."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r428')


def reader(book):
    a = book.index('% begin r428')
    body = book[a:book.index('% end r428', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r428:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{8}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r428:four:') + '\n'
