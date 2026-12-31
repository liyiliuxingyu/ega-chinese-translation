"""EGA IV.2, semilocal formal fibres and the local maps of a completion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1469')


def reader(book):
    a = book.index(r'\egap{7.3.13}')
    b = book.index(r'\egas{7.3.16}{命题}', a)
    c = book.index(r'\egas{7.4.6}{命题}', b)
    d = book.index(r'\egas{7.4.7}{推论}', c)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{半局部环的形式纤维}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{3}
\section*{半局部环的形式纤维}
\src{195、196}
\renewcommand{\newscope}{IV-7}
"""
    second = r"""
\section*{完备化后的局部同态}
\src{202、203}
"""
    return head + book[a:b].strip() + '\n' + second + book[c:d].strip()
