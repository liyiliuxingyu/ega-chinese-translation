"""IV.3, Introduction and 10.1.1 to 10.1.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r524')


def reader(book):
    a = book.index('% begin r524')
    body = book[a:book.index('% end r524', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r524:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{9}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{雅各布森预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r524:four:') + '\n'
