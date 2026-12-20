"""IV.3, 13.2.9 and removal of the catenarity hypothesis."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r736')


def reader(book):
    a = book.index('% begin r736')
    body = book[a:book.index('% end r736', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r736:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{在纤维分支的泛点检验维数等式}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r736:four:') + '\n'
