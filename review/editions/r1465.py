"""EGA IV.2, integral generators, local completeness and a finite domain with two maximal ideals."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1465')


def reader(book):
    start = book.index(r'\egas{6.12.8}{推论}')
    end = book.index(r'\egas{6.12.9}{命题}', start)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{有限代数的完备性}
\setcounter{chapter}{4}
\setcounter{section}{6}
\setcounter{subsection}{12}
\section*{有限代数的完备性}
\src{167}
\renewcommand{\newscope}{IV-6}
"""
    return head + book[start:end].strip()
