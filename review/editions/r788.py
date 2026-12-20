"""IV.3, 14.2.1-2, the dimension formula."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r788')


def reader(book):
    a = book.index('% begin r788')
    body = book[a:book.index('% end r788', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r788:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{开态射与维数公式}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r788:four:') + '\n'
