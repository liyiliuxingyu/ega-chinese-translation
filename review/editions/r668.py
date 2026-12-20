"""IV.3, 12.1.7 and 12.1.8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r668')


def reader(book):
    a = book.index('% begin r668')
    body = book[a:book.index('% end r668', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r668:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{态射的性质成立的开集与两个退化例}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r668:four:') + '\n'
