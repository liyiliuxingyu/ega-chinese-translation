"""EGA III.1, algebraization, the support condition and separation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1417')


def reader(book):
    beginning = book.index(r'\egapar{5.1.1}', book.index('% ---- BEGIN c3_s05a.tex ----'))
    end = book.index(r'\egastatement{5.1.8}{推论}', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{存在性定理中的支集和分离条件}
\setcounter{chapter}{3}
\setcounter{section}{5}
\setcounter{subsection}{1}
\section*{存在性定理中的支集和分离条件}
\src{149–151}

"""
    return head + book[beginning:end].strip()
