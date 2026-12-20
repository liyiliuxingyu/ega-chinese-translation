"""IV.3, 14.4.10, open restrictions and the need for Noetherian hypotheses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r852')


def reader(book):
    a = book.index('% begin r852')
    body = book[a:book.index('% end r852', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r852:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{谢瓦莱判据的适用范围与分支上的开性}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r852:four:') + '\n'
