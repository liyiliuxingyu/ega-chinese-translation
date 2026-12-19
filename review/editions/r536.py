"""IV.3, 10.4.12 to 10.4.14 (IV.4 addenda, list 3 B, 31)."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r536')


def reader(book):
    a = book.index('% begin r536')
    body = book[a:book.index('% end r536', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r536:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{雅各布森预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r536:four:') + '\n'
