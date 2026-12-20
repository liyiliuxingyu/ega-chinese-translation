"""IV.3, 12.2.1 statement and first proof paragraphs."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r672')


def reader(book):
    a = book.index('% begin r672')
    body = book[a:book.index('% end r672', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r672:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{固有态射的纤维与几何整性}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r672:four:') + '\n'
