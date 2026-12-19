"""IV.3, 11.8.1 to 11.8.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r624')


def reader(book):
    a = book.index('% begin r624')
    body = book[a:book.index('% end r624', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r624:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{7}
\markboth{第四章第三分册}{平坦性的赋值判据}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r624:four:') + '\n'
