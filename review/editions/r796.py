"""IV.3, 14.2.6-7, shrinking about a fibre."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r796')


def reader(book):
    a = book.index('% begin r796')
    body = book[a:book.index('% end r796', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r796:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{缩小纤维的开邻域}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r796:four:') + '\n'
