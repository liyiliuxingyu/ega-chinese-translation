"""IV.3, 14.4.1, Chevalley criterion and the corrected hypothesis."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r824')


def reader(book):
    a = book.index('% begin r824')
    body = book[a:book.index('% end r824', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r824:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{普遍开态射的谢瓦莱判据}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r824:four:') + '\n'
