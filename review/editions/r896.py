"""IV.3, pointwise descent for normal flatness, (11.2.10)."""
from delta import apply


def revise(book):
    return apply(book, 'r896')


def reader(book):
    a = book.index('% begin r896')
    body = book[a:book.index('% end r896', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第四章第三分册}{雷诺定理的逐点形式}
""" + body + '\n'
