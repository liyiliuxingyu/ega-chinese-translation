"""IV.3, 10.7.1 to 10.7.3."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r548')


def reader(book):
    a = book.index('% begin r548')
    body = book[a:book.index('% end r548', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r548:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}
\setcounter{section}{10}
\setcounter{subsection}{6}
\markboth{第四章第三分册}{例与反例}
""" + body.replace(r'\hyperlink{new:IV-10:', r'\hyperlink{r548:four:') + '\n'
