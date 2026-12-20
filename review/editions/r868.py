"""IV.3, 14.5.10, the theorem of Mumford and reductions I-III."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r868')


def reader(book):
    a = book.index('% begin r868')
    body = book[a:book.index('% end r868', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r868:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{有限满射换底后的局部截面}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r868:four:') + '\n'
