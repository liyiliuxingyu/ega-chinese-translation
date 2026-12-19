"""IV.3, Introduction and 11.1.1 to 11.1.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r564')


def reader(book):
    a = book.index('% begin r564')
    body = book[a:book.index('% end r564', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r564:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{平坦点集（诺特情形）}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r564:four:') + '\n'
