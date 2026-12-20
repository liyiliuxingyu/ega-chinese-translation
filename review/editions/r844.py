"""IV.3, 14.4.6-7, equidimensionality and local dimension formulae."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r844')


def reader(book):
    a = book.index('% begin r844')
    body = book[a:book.index('% end r844', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r844:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{局部环的等维性与纤维维数公式}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r844:four:') + '\n'
