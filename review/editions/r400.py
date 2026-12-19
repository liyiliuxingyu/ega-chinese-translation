"""IV.3, 8.2.8 to 8.3.4, topology, stalks and constructibility."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r400')


def reader(book):
    a = book.index('% begin r400')
    body = book[a:book.index('% end r400', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r400:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r400:four:') + '\n'
