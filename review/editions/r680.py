"""IV.3, 12.2.2 and 12.2.3 i ii."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r680')


def reader(book):
    a = book.index('% begin r680')
    body = book[a:book.index('% end r680', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r680:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{纤维上的半连续性与退化例}
""" + body.replace(r'\hyperlink{new:IV-12:', r'\hyperlink{r680:four:') + '\n'
