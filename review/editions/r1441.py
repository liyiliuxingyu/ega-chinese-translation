"""EGA IV.2, Jacobson radical, nilradical and geometric reduction over a purely inseparable field extension."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1441')


def reader(book):
    beginning = book.index(r'\egas{4.6.2}{定义}')
    end = book.index(r'\egas{4.6.8}{推论}', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{几何约化与纯不可分扩域}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{6}
\section*{几何约化与纯不可分扩域}
\src{68--70}
\renewcommand{\newscope}{IV-4}
"""
    return head + book[beginning:end].strip()
