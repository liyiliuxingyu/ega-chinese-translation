"""EGA IV.4, the inverse image of the Jacobson radical in a finite algebra."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1505')


def reader(book):
    a=book.index(r'\egas{18.5.7}{注记}')
    b=book.index(r'\egas{18.5.11}',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{亨泽尔环与有限代数}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{5}
\section*{亨泽尔环与有限代数}
\src{130}
\renewcommand{\newscope}{IV-18}
"""
    return head + book[a:b].strip()
