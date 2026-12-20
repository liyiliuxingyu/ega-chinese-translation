"""IV.3, 14.5.10, the birational reduction and conclusion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r872')


def reader(book):
    a = book.index('% begin r872')
    body = book[a:book.index('% end r872', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r872:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{芒福德命题的双有理归结}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r872:four:') + '\n'
