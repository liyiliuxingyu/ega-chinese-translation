"""IV.3, 14.5.8-9, lifting rational points and a quasi-section criterion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r864')


def reader(book):
    a = book.index('% begin r864')
    body = book[a:book.index('% end r864', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r864:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{有理点的提升与拟截面判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r864:four:') + '\n'
