"""IV.3, 14.3.3.1-4, universal openness at a point."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r804')


def reader(book):
    a = book.index('% begin r804')
    body = book[a:book.index('% end r804', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r804:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{逐点普遍开性的检验与运算}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r804:four:') + '\n'
