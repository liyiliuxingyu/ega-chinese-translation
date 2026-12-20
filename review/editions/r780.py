"""IV.3, 14.1.3 and the nonconstructibility of the open locus."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r780')


def reader(book):
    a = book.index('% begin r780')
    body = book[a:book.index('% end r780', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r780:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{态射在其处开的点集与局部可构造性}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r780:four:') + '\n'
