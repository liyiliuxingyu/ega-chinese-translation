"""IV.3, 13.2.1 to 13.2.3."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r724')


def reader(book):
    a = book.index('% begin r724')
    body = book[a:book.index('% end r724', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r724:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{不可约预概形间的局部等维支配态射}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r724:four:') + '\n'
