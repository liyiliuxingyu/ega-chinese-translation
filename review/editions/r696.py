"""IV.3, 12.3.1 and 12.3.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r696')


def reader(book):
    a = book.index('% begin r696')
    body = book[a:book.index('% end r696', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r696:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{逐纤维射影性与射影维数}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r696:four:') + '\n'
