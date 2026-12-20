"""IV.3, 12.2.3 iii to v."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r684')


def reader(book):
    a = book.index('% begin r684')
    body = book[a:book.index('% end r684', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r684:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{嵌入相伴素循环与固有性}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r684:four:') + '\n'
