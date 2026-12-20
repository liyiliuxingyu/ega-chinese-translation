"""IV.3, 11.10.1 to 11.10.10."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r644')


def reader(book):
    a = book.index('% begin r644')
    body = book[a:book.index('% end r644', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r644:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{9}
\markboth{第四章第三分册}{在概形意义下支配的态射族和在概形意义下稠密的子预概形族}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r644:four:') + '\n'
