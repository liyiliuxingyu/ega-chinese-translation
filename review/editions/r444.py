"""IV.3, 8.10.5.1, Chow lemma, cases (xii) to (xiv), and 8.10.5.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r444')


def reader(book):
    a = book.index('% begin r444')
    body = book[a:book.index('% end r444', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r444:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{10}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r444:four:') + '\n'
