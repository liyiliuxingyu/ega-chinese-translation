"""IV.3, 11.9.16 to 11.9.18."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r640')


def reader(book):
    a = book.index('% begin r640')
    body = book[a:book.index('% end r640', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r640:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{分离性的纤维判据与普遍单射}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r640:four:') + '\n'
