"""EGA III.1, cohomology, filtrations and the misprinted reference in 4.1.7.12."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1393')


def reader(book):
    beginning = book.index(r'\egastatement{4.1.5}{定理}')
    end = book.index(r'\egastatement{4.1.9}{推论}', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{比较定理的仿射形式}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{1}
\section*{比较定理的仿射形式}
\src{125 至 129}

"""
    return head + book[beginning:end].strip()
