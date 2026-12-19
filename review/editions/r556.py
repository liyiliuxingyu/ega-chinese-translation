"""IV.3, 10.9.1 to 10.9.6."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r556')


def reader(book):
    a = book.index('% begin r556')
    body = book[a:book.index('% end r556', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r556:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{8}
\markboth{第四章第三分册}{极大谱与超预概形}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r556:four:') + '\n'
