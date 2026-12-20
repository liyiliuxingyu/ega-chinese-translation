"""IV.3, 12.0.1 to 12.1.1 (statement and reduction)."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r648')


def reader(book):
    a = book.index('% begin r648')
    body = book[a:book.index('% end r648', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r648:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{-1}
\markboth{第四章第三分册}{纤维的局部性质与零茎问题}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r648:four:') + '\n'
