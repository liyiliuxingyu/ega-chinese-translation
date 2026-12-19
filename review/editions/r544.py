"""IV.3, 10.6.1 to 10.6.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r544')


def reader(book):
    a = book.index('% begin r544')
    body = book[a:book.index('% end r544', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r544:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{雅各布森预概形中的维数}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r544:four:') + '\n'
