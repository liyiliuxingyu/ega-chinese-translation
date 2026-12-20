"""IV.3, 14.5.12, descent of relative ampleness and end of section 14."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r880')


def reader(book):
    a = book.index('% begin r880')
    body = book[a:book.index('% end r880', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r880:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{相对丰沛性的下降}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r880:four:') + '\n'
