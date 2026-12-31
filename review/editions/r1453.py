"""EGA IV.2, ideals of definition and maximal chains in irreducible preschemes locally of finite type."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1453')


def reader(book):
    start = book.index(r'\egap{5.1.6}')
    stop = book.index(r'\egas{5.1.8}{推论}', start)
    other = book.index(r'\egas{5.2.1}{命题}', stop)
    end = book.index(r'\egas{5.2.2}{推论}', other)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{定义理想与局部维数}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{1}
\section*{定义理想与余维数}
\src{87}
\renewcommand{\newscope}{IV-5}
"""
    second = r"""
\clearpage
\section*{闭点处的维数}
\src{90}
"""
    first = book[start:stop].strip()
    first = first.replace('需要两个生成元。', r'需要\mbox{两个生成元。}')
    last = book[other:end].strip()
    marker = r'\noindent\textbf{译者补证（闭点与极大链）。}'
    if last.count(marker) != 1:
        raise ValueError('闭点与极大链的补证题头有变')
    last = last.replace(marker, '\\clearpage\n' + marker)
    return head + first + '\n' + second + last
