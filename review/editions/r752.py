"""IV.3, 13.3.1, condition b and the role of the base."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r752')


def reader(book):
    a = book.index('% begin r752')
    body = book[a:book.index('% end r752', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r752:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{局部等维判据与底的两个条件}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r752:four:') + '\n'
