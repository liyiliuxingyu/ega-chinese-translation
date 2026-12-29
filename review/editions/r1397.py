"""EGA III.1, completion at a point and the vanishing of higher direct images."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1397')


def reader(book):
    beginning = book.index(r'\egastatement{4.2.1}{命题}', book.index('% ---- BEGIN c3_s04a.tex ----'))
    end = book.index(r'\subsection{Zariski 连通性定理}', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{固有态射的纤维与完备化}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{2}
\section*{固有态射的纤维与完备化}
\src{129、130}

"""
    return head + book[beginning:end].strip()
