"""EGA III.1, the exact transition sequence and annihilation before formal completion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1421')


def reader(book):
    first = book.index(r'\egastatement{5.2.3}{命题}', book.index('% ---- BEGIN c3_s05a.tex ----'))
    end = book.index(r'\egastatement{5.2.4}{推论}', first)
    second = book.index(r'\egastatement{5.3.4}{引理}', end)
    last = book.index(r'\egapar{5.3.5}', second)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{各阶商层与零化理想}
\setcounter{chapter}{3}
\setcounter{section}{5}
\setcounter{subsection}{2}
\section*{各阶商层与零化理想}
\src{151、152}
"""
    mid = r"""
\clearpage\noindent\textit{下接同节引理（5.3.4）。}\par\nobreak
\setcounter{subsection}{3}
\src{154、155}
"""
    return head + book[first:end].strip() + mid + book[second:last].strip()
