"""IV.3, section 13 introduction and 13.1.1 to 13.1.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r712')


def reader(book):
    a = book.index('% begin r712')
    body = book[a:book.index('% end r712', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r712:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{等维态射与纤维分支的维数下界}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r712:four:') + '\n'
