"""EGA IV.4, the semilocal case and factorisation through the image of a monogenic algebra."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1509')


def reader(book):
    a=book.index(r'\egas{18.5.11}{定理}')
    b=book.index(r'\egas{18.5.13}',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{亨泽尔条件与幂等元的提升}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{5}
\section*{亨泽尔条件与幂等元的提升}
\src{130--132}
\renewcommand{\newscope}{IV-18}
"""
    return head + book[a:b].strip()
