"""IV.3, 10.5.1 to 10.5.10."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r540')


def reader(book):
    a = book.index('% begin r540')
    body = book[a:book.index('% end r540', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r540:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{诺特雅各布森预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r540:four:') + '\n'
