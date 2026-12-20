"""IV.3, 13.3.7-8, codimension and flat base change."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r764')


def reader(book):
    a = book.index('% begin r764')
    body = book[a:book.index('% end r764', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r764:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{纤维中余维数的下半连续性及平坦换底}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r764:four:') + '\n'
