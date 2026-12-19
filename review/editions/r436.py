"""IV.3, 8.10.1 to 8.10.4, openness, dominance, separatedness and additions."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r436')


def reader(book):
    a = book.index('% begin r436')
    body = book[a:book.index('% end r436', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r436:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r436:four:') + '\n'
