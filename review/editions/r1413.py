"""EGA III.1, topology on a finite algebra and the direct image under completion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1413')


def reader(book):
    beginning = book.index(r'\egastatement{4.8.1}{命题}', book.index('% ---- BEGIN c3_s04e.tex ----'))
    end = book.index(r'\egastatement{4.8.4}{推论}', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{有限形式态射的拓扑条件}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{8}
\section*{有限形式态射的拓扑条件}
\src{146、147}

"""
    return head + book[beginning:end].strip()
