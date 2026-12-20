"""IV.3, 13.1.4 to 13.1.7."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r720')


def reader(book):
    a = book.index('% begin r720')
    body = book[a:book.index('% end r720', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r720:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{孤立点与纤维维数的上界}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r720:four:') + '\n'
