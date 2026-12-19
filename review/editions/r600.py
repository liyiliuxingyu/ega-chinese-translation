"""IV.3, 11.4.1 to 11.4.5."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r600')


def reader(book):
    a = book.index('% begin r600')
    body = book[a:book.index('% end r600', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r600:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{平坦性沿任意态射的下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r600:four:') + '\n'
