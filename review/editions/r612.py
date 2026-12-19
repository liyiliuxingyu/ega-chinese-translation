"""IV.3, 11.5.5 and the two lemmas."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r612')


def reader(book):
    a = book.index('% begin r612')
    body = book[a:book.index('% end r612', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r612:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{整扩张与纤维上平坦性的下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r612:four:') + '\n'
