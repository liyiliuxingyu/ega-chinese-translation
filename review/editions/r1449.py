"""EGA IV.2, the least field of definition of the reduced subscheme in 4.8.15 (i)."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1449')


def reader(book):
    start = book.index(r'\egas{4.8.14}{命题}')
    end = book.index(r'（ii）给定（\hyperlink{new:IV-4:4.8.2}', start)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{约化闭子预概形的最小定义域}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{8}
\section*{约化闭子预概形的最小定义域}
\src{83、84}
\renewcommand{\newscope}{IV-4}
"""
    return head + book[start:end].strip()
