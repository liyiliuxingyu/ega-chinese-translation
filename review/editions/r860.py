"""IV.3, 14.5.3-7, quasi-sections over complete local rings and curves."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r860')


def reader(book):
    a = book.index('% begin r860')
    body = book[a:book.index('% end r860', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r860:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{拟截面的构造与一维正则底}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r860:four:') + '\n'
