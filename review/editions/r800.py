"""IV.3, 14.3.1-3, universal openness."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r800')


def reader(book):
    a = book.index('% begin r800')
    body = book[a:book.index('% end r800', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r800:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{普遍开态射及其逐点定义}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r800:four:') + '\n'
