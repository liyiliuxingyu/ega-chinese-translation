"""IV.3, 11.9.7 to 11.9.11."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r632')


def reader(book):
    a = book.index('% begin r632')
    body = book[a:book.index('% end r632', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r632:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{分离族的平坦换底与一个反例}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r632:four:') + '\n'
