"""IV.3, 14.4.1.3, openness of a locally quasi-finite morphism."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r832')


def reader(book):
    a = book.index('% begin r832')
    body = book[a:book.index('% end r832', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r832:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{局部拟有限态射的开性与判据的证明}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r832:four:') + '\n'
