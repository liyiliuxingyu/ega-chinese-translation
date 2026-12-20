"""IV.3, 13.2.4 to 13.2.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r728')


def reader(book):
    a = book.index('% begin r728')
    body = book[a:book.index('% end r728', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r728:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{局部环与纤维维数不等式的比较}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r728:four:') + '\n'
