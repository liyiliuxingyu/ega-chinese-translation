"""IV.3, 10.10.1 to 10.10.5."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r560')


def reader(book):
    a = book.index('% begin r560')
    body = book[a:book.index('% end r560', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r560:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{塞尔的代数空间}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r560:four:') + '\n'
