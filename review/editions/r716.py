"""IV.3, Chevalley theorem 13.1.3."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r716')


def reader(book):
    a = book.index('% begin r716')
    body = book[a:book.index('% end r716', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r716:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{谢瓦莱半连续性定理}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r716:four:') + '\n'
