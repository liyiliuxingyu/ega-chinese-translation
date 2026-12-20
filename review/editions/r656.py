"""IV.3, 12.1.1.4 and 12.1.1.5."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r656')


def reader(book):
    a = book.index('% begin r656')
    body = book[a:book.index('% end r656', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r656:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{纤维相伴素循环的特化}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r656:four:') + '\n'
