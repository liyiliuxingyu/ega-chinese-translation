"""IV.3, archival and preliminary leaves, 8.1.1 to 8.1.3."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r392')


def reader(book):
    a = book.index('% begin r392')
    body = book[a:book.index('% end r392', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r392:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r392:four:') + '\n'
