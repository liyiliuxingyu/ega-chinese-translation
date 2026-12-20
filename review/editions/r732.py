"""IV.3, 13.2.7 and 13.2.8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r732')


def reader(book):
    a = book.index('% begin r732')
    body = book[a:book.index('% end r732', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r732:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{维数不等式取等的分支判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r732:four:') + '\n'
