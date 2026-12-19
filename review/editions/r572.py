"""IV.3, 11.2.6 to 11.2.8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r572')


def reader(book):
    a = book.index('% begin r572')
    body = book[a:book.index('% end r572', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r572:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{预概形射影极限的平坦性}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r572:four:') + '\n'
