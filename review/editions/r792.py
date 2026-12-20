"""IV.3, 14.2.3-5, dimensions of fibres."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r792')


def reader(book):
    a = book.index('% begin r792')
    body = book[a:book.index('% end r792', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r792:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{纤维分支的维数与局部常性}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r792:four:') + '\n'
