"""EGA IV.2, residual fields of completed tensor products and the semilocal hypothesis."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1473')


def reader(book):
    start = book.index(r'\egas{7.5.5}{引理}')
    end = book.index(r'\egas{7.5.8}{注}', start)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{完备张量积与剩余域}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{5}
\section*{完备张量积与剩余域}
\src{207、208}
\renewcommand{\newscope}{IV-7}
"""
    return head + book[start:end].strip()
