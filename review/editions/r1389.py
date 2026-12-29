"""EGA III.1, topology of cohomology on a proper formal scheme."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1389')


def reader(book):
    beginning = book.index(r'\egastatement{3.4.2}{定理}')
    end = book.index(r'% ---- END c3_s03.tex ----', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{固有形式态射的有限性定理}
\setcounter{chapter}{3}
\setcounter{section}{3}
\setcounter{subsection}{4}
\section*{固有形式态射的有限性定理}
\src{119 至 122}

"""
    return head + book[beginning:end].strip()
