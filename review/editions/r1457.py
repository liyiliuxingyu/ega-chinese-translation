"""EGA IV.2, polynomial dimensions over a one-dimensional non-Noetherian local domain."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1457')


def reader(book):
    start = book.index(r'\egap{5.5.1}')
    end = book.index(r'\egas{5.5.5}{推论}', start)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{多项式环的维数}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{5}
\section*{多项式环的维数}
\src{94、95}
\renewcommand{\newscope}{IV-5}
"""
    return head + book[start:end].strip()
