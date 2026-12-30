"""EGA III.2, the rank inequality and monomial relations in dimension three."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1433')


def reader(book):
    beginning = book.index(r'\egas{7.6.11}{注记}\hypertarget{cov:3:7.6.11}')
    end = book.index(r'% end r206', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第二分册　第三章}{秩不等式与三维正则局部环}
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{6}
\section*{秩不等式与三维正则局部环}
\src{64、65}
\renewcommand{\newscope}{III-2}
"""
    return head + book[beginning:end].strip()
