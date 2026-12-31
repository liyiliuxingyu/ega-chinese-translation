"""EGA IV.2, normal flatness and depth of a square-zero thickening."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1461')


def reader(book):
    start = book.index(r'\egap{6.10.1}')
    end = book.index(r'% end r466', start)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{法向平坦性与深度}
\setcounter{chapter}{4}
\setcounter{section}{6}
\setcounter{subsection}{10}
\section*{法向平坦性与深度}
\src{155--158}
\renewcommand{\newscope}{IV-6}
"""
    text = book[start:end].strip()
    return head + text.replace(r'（ii）若 $\J$ 局部幂零', r'\clearpage （ii）若 $\J$ 局部幂零')
