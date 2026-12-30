"""EGA IV.2, Jacobson radicals and extension of scalars for left modules."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1437')


def reader(book):
    beginning = book.index(r'\egap{2.5.8.8}')
    end = book.index(r'% end r302', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{雅各布森根与左模的换环}
\setcounter{chapter}{4}
\setcounter{section}{2}
\setcounter{subsection}{5}
\section*{雅各布森根与左模的换环}
\src{26、27}
\renewcommand{\newscope}{IV-2}
"""
    return head + book[beginning:end].strip()
