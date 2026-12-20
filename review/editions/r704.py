"""IV.3, 12.3.3.1 to 12.3.3.4 and part II."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r704')


def reader(book):
    a = book.index('% begin r704')
    body = book[a:book.index('% end r704', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r704:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{模一个正则元的正合性与同调的完备化}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r704:four:') + '\n'
