"""IV.3, 13.2.10 to 13.2.12."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r740')


def reader(book):
    a = book.index('% begin r740')
    body = book[a:book.index('% end r740', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r740:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{纤维各不可约分支的维数集}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r740:four:') + '\n'
