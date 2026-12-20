"""IV.3, 14.4.8-9, finite base changes and descent of openness."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r848')


def reader(book):
    a = book.index('% begin r848')
    body = book[a:book.index('% end r848', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r848:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{有限换底、正规化与普遍开性的下降}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r848:four:') + '\n'
