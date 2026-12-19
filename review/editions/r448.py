"""IV.3, 8.11.1 to 8.11.6, quasi-finite morphisms, closed immersions and universal homeomorphisms."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r448')


def reader(book):
    a = book.index('% begin r448')
    body = book[a:book.index('% end r448', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r448:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}
\setcounter{section}{8}
\setcounter{subsection}{10}
\markboth{第四章第三分册}{预概形的射影极限}
""" + body.replace(r'\hyperlink{new:IV-8:', r'\hyperlink{r448:four:') + '\n'
