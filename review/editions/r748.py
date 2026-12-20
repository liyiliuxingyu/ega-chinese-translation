"""IV.3, 13.3.1.1."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r748')


def reader(book):
    a = book.index('% begin r748')
    body = book[a:book.index('% end r748', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r748:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{在指定纤维上有限的仿射空间态射}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r748:four:') + '\n'
