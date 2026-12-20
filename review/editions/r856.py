"""IV.3, 14.5.1-2, codimension and hypersurface sections."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r856')


def reader(book):
    a = book.index('% begin r856')
    body = book[a:book.index('% end r856', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r856:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{普遍开态射与拟截面}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r856:four:') + '\n'
