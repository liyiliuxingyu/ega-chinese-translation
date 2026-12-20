"""IV.3, 14.4.2-3, comparing dimensions along a fibre."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r836')


def reader(book):
    a = book.index('% begin r836')
    body = book[a:book.index('% end r836', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r836:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{纤维上的普遍开性与维数比较}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r836:four:') + '\n'
