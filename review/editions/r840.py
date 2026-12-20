"""IV.3, 14.4.4-5, Chevalley criterion and a neighbourhood variant."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r840')


def reader(book):
    a = book.index('% begin r840')
    body = book[a:book.index('% end r840', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r840:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{谢瓦莱判据及其邻域形式}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r840:four:') + '\n'
