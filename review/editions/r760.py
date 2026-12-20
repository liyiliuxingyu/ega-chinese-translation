"""IV.3, 13.3.4-6 and the local dimension formula."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r760')


def reader(book):
    a = book.index('% begin r760')
    body = book[a:book.index('% end r760', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r760:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{各分支的维数公式和局部等维判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r760:four:') + '\n'
