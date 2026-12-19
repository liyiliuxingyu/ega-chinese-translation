"""IV.3, 11.9.1 to 11.9.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r628')


def reader(book):
    a = book.index('% begin r628')
    body = book[a:book.index('% end r628', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r628:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{8}
\markboth{第四章第三分册}{模层同态的分离族与换底}
""" + body.replace(r'\hyperlink{new:IV-11:', r'\hyperlink{r628:four:') + '\n'
