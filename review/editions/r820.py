"""IV.3, 14.3.13-14, fibre dimensions and openness at a maximal point."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r820')


def reader(book):
    a = book.index('% begin r820')
    body = book[a:book.index('% end r820', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r820:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{极大点处的纤维维数与开性}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r820:four:') + '\n'
