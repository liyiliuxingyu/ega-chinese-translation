"""IV.3, 10.8.1 to 10.8.8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r552')


def reader(book):
    a = book.index('% begin r552')
    body = book[a:book.index('% end r552', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r552:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{7}
\markboth{第四章第三分册}{修正深度}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r552:four:') + '\n'
