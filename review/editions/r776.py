"""IV.3, 14.1.1-2 and a neighborhood basis."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r776')


def reader(book):
    a = book.index('% begin r776')
    body = book[a:book.index('% end r776', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r776:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{0}
\markboth{第四章第三分册}{一点处的开性及邻域基}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r776:four:') + '\n'
