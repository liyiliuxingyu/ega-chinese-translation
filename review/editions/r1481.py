"""EGA IV.2, exceptional fibres of completion on an excellent cuspidal curve."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1481')


def reader(book):
    a = book.index(r'\egas{7.8.2}{定义}')
    b = book.index('% end r550', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{卓越环的完备化}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{8}
\section*{卓越环的完备化}
\src{214--216}
\renewcommand{\newscope}{IV-7}
"""
    return head + book[a:b].strip()
