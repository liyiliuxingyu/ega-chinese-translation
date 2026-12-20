"""IV.3, 14.1.4-6, openness along a fibre."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r784')


def reader(book):
    a = book.index('% begin r784')
    body = book[a:book.index('% end r784', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r784:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{1}
\markboth{第四章第三分册}{一条纤维上的开性与一般化点的提升}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r784:four:') + '\n'
