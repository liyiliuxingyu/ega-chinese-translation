"""IV.3, 8.5.1 to 8.5.3, descent of finitely presented modules."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r412')


def reader(book):
    a = book.index('% begin r412')
    body = book[a:book.index('% end r412', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r412:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r412:four:') + '\n'
