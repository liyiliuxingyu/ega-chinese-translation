"""IV.3, 12.1.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r660')


def reader(book):
    a = book.index('% begin r660')
    body = book[a:book.index('% end r660', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r660:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{平坦态射在不可约分支上的限制}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r660:four:') + '\n'
