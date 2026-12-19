"""IV.3, 11.3.8 and 11.3.9."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r588')


def reader(book):
    a = book.index('% begin r588')
    body = book[a:book.index('% end r588', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r588:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{正则序列、单射与余核平坦性}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r588:four:') + '\n'
