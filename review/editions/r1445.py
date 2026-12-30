"""EGA IV.2, local and geometric lengths at maximal points of support."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1445')


def reader(book):
    start = book.index(r'\egas{4.7.1}{引理}')
    stop = book.index(r'\egas{4.7.3}{命题}', start)
    other = book.index(r'\egas{4.7.5}{定义}', stop)
    end = book.index(r'\egas{4.7.8}{命题}', other)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{局部长度与几何长度}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{7}
\section*{平坦局部同态与模的长度}
\src{75}
\renewcommand{\newscope}{IV-4}
"""
    second = r"""
\section*{支集的极大点与几何长度}
\src{77、78}
"""
    return head + book[start:stop].strip() + '\n' + second + book[other:end].strip()
