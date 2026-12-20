"""IV.3, 13.3.1, first three conditions and corrected proof."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r744')


def reader(book):
    a = book.index('% begin r744')
    body = book[a:book.index('% end r744', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r744:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{局部等维态射的前三个条件}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r744:four:') + '\n'
