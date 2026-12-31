"""EGA IV.4, zero homology and separation in regularity criteria."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1525')


def reader(book):
    a=book.index(r'\egas{19.5.2}{推论}',book.index('% BEGIN section16-body.tex'))
    b=book.index(r'\egap{19.5.5.1}',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{正则性与同调}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{5}
\section*{正则性与同调}
\src{205--207}
\renewcommand{\newscope}{IV-19}
"""
    return head + book[a:b].strip()
