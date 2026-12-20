"""IV.3, 14.5.11 and 14.5.11.1, descent of affineness and corrected section diagram."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r876')


def reader(book):
    a = book.index('% begin r876')
    body = book[a:book.index('% end r876', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r876:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{5}
\markboth{第四章第三分册}{仿射性的下降}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r876:four:') + '\n'
