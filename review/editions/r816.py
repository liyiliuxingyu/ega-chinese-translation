"""IV.3, 14.3.10-12, fibre dimensions over valuation rings."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r816')


def reader(book):
    a = book.index('% begin r816')
    body = book[a:book.index('% end r816', a)].strip()
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m: m[0] + r'\hypertarget{r816:four:' +
                  (m[1] or m[2]) + '}{}', body)
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{赋值环上的纤维维数与阿廷的命题}
""" + body.replace(r'\hyperlink{new:IV-13-15:', r'\hyperlink{r816:four:') + '\n'
