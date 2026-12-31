"""EGA IV.3, descent of flatness and nilpotence of the Jacobson radical."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1485')


def reader(book):
    a = book.index(r'\egas{11.4.3}{推论}')
    b = book.index(r'\egas{11.4.4}{推论}', a)
    c = book.index(r"\emph{III）归结到 $A'$ 的剩余域", b)
    d = book.index(r'\emph{IV）证明的结束。}', c)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第三分册}{平坦性的下降与雅各布森根}
\setcounter{chapter}{4}
\setcounter{section}{11}
\setcounter{subsection}{4}
\section*{平坦性的下降与雅各布森根}
\src{145}
\renewcommand{\newscope}{IV-11}
"""
    part = r"""\clearpage
\section*{定理（11.6.1）证明的第三步}
\src{155--157}
"""
    def clean(t):
        return t.rsplit(r'\Needspace', 1)[0].strip()
    return head + clean(book[a:b]) + '\n' + part + clean(book[c:d])
