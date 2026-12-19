"""IV.3, 8.12.6 to 8.12.8, Zariski main theorem, finite presentation and quasi-projectivity."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r456')


def reader(book):
    a = book.index('% begin r456')
    body = book[a:book.index('% end r456', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r456:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{12}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r456:four:') + '\n'
