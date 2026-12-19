"""IV.3, 11.5.1 to 11.5.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r608')


def reader(book):
    a = book.index('% begin r608')
    body = book[a:book.index('% end r608', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r608:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{任意态射下平坦性的下降}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r608:four:') + '\n'
