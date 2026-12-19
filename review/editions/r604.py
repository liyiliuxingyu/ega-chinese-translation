"""IV.3, 11.4.6 to 11.4.13."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r604')


def reader(book):
    a = book.index('% begin r604')
    body = book[a:book.index('% end r604', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r604:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{符号幂及阿廷底上的逐点下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r604:four:') + '\n'
