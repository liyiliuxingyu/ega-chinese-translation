"""EGA III.1, completion of Hom and Ext."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1405')


def reader(book):
    beginning = book.index(r'\egastatement{4.5.1}{命题}', book.index('% ---- BEGIN c3_s04c.tex ----'))
    end = book.index(r'% ---- END c3_s04c.tex ----', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{同态模的完备化}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{5}
\section*{同态模的完备化}
\src{138、139}

"""
    return head + book[beginning:end].strip()
