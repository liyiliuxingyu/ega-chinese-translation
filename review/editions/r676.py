"""IV.3, 12.2.1.1 to 12.2.1.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r676')


def reader(book):
    a = book.index('% begin r676')
    body = book[a:book.index('% end r676', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r676:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{分支维数与纤维的总重数}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r676:four:') + '\n'
