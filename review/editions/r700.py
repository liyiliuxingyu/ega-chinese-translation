"""IV.3, 12.3.3 statement and first reduction."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r700')


def reader(book):
    a = book.index('% begin r700')
    body = book[a:book.index('% end r700', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r700:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{纤维同调的消失与诺特逼近}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r700:four:') + '\n'
