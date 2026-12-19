"""IV.3, 11.3.13 to 11.3.17."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r596')


def reader(book):
    a = book.index('% begin r596')
    body = book[a:book.index('% end r596', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r596:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{约化、正规、单支性与有限表示的下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r596:four:') + '\n'
