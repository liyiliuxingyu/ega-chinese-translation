"""EGA IV.4, radicals in an etale extension and the order of coprime factors."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1513')


def reader(book):
    a=book.index(r'\egas{18.5.13}{注记}')
    b=book.index(r'\egas{18.5.16}',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{互素分解与有限平展代数}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{5}
\section*{互素分解与有限平展代数}
\src{132--134}
\renewcommand{\newscope}{IV-18}
"""
    c=book.index(r'\egas{18.5.14}',a,b)
    return head+book[a:c].strip()+'\n\\clearpage\n'+book[c:b].strip()
