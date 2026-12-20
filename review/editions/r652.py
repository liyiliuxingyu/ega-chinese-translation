"""IV.3, 12.1.1.1 to 12.1.1.3."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r652')


def reader(book):
    a = book.index('% begin r652')
    body = book[a:book.index('% end r652', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r652:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{一般化与纤维的局部性质}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r652:four:') + '\n'
