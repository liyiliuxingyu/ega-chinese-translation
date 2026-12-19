"""IV.3, 11.3.1 to 11.3.7."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r584')


def reader(book):
    a = book.index('% begin r584')
    body = book[a:book.index('% end r584', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r584:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{消去诺特性假设与法向平坦性}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r584:four:') + '\n'
