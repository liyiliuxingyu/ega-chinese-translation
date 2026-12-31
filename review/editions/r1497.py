"""EGA IV.4, finite etale algebras and closed points over a complete ring."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1497')


def reader(book):
    a=book.index(r'\egas{18.3.2}{命题}')
    b=book.index(r'\Needspace',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{有限平展代数与完备性}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{3}
\section*{有限平展代数与完备性}
\src{115--117}
\renewcommand{\newscope}{IV-18}
"""
    return head + book[a:b].strip()
