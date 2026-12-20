"""IV.3, 14.3.8-9, regular curves and the universal openness locus."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r812')


def reader(book):
    a = book.index('% begin r812')
    body = book[a:book.index('% end r812', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r812:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{正则曲线上的判据与普遍开点集}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r812:four:') + '\n'
