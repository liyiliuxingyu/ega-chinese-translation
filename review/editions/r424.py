"""IV.3, 8.8.1, 8.8.2 and proof of (i), descent of morphisms."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r424')


def reader(book):
    a = book.index('% begin r424')
    body = book[a:book.index('% end r424', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r424:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{7}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r424:four:') + '\n'
