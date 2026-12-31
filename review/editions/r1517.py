"""EGA IV.4, henselisation and strict henselisation at the maximal ideals."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1517')


def reader(book):
    a=book.index(r'\egap{18.6.7}')
    b=book.index(r'\egas{18.6.8}',a)
    c=book.index(r'\egap{18.8.9}',b)
    d=book.index(r'\egas{18.8.10}',c)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{半局部环的亨泽尔化}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{6}
\section*{半局部环的亨泽尔化}
\src{138--139}
\renewcommand{\newscope}{IV-18}
"""
    second=r"""\clearpage
\markboth{第四章第四分册}{半局部环的严格亨泽尔化}
\setcounter{subsection}{8}
\section*{半局部环的严格亨泽尔化}
\src{147--148}
"""
    defs='\n'.join(next(l for l in book.splitlines() if l.startswith(key)) for key in (
        r'\providecommand{\EgaHens}',r'\providecommand{\EgaLoc}',
        r'\providecommand{\EgaSloc}',r'\newcommand{\egahs}'))
    return head+defs+'\n'+book[a:b].strip()+'\n'+second+book[c:d].strip()
