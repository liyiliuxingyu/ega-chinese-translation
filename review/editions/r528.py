"""IV.3, 10.2.1 to 10.2.8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r528')


def reader(book):
    a = book.index('% begin r528')
    body = book[a:book.index('% end r528', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r528:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{雅各布森预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r528:four:') + '\n'
