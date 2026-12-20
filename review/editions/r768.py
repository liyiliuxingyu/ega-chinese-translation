"""IV.3, 13.3.9 and two examples of base change."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r768')


def reader(book):
    a = book.index('% begin r768')
    body = book[a:book.index('% end r768', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r768:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{换底后局部等维性失效的两个例子}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r768:four:') + '\n'
