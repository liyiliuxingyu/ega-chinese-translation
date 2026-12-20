"""IV.3, 12.1.3 to 12.1.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r664')


def reader(book):
    a = book.index('% begin r664')
    body = book[a:book.index('% end r664', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r664:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{修正深度与纤维上的塞尔条件}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r664:four:') + '\n'
