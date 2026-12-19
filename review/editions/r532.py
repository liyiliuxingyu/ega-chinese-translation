"""IV.3, 10.3.1 to 10.4.11 including 10.4.11.1."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r532')


def reader(book):
    a = book.index('% begin r532')
    body = book[a:book.index('% end r532', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r532:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{雅各布森预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r532:four:') + '\n'
