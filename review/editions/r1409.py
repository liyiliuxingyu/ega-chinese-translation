"""EGA III.1, detection of flatness and injectivity on the residue field and formal completion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1409')


def reader(book):
    beginning = book.index(r'\egastatement{4.6.7.1}{引理}', book.index('% ---- BEGIN c3_s04d.tex ----'))
    end = book.index(r'% ---- END c3_s04d.tex ----', beginning)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{由剩余域及完备化判别同态}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{6}
\section*{由剩余域及完备化判别同态}
\src{143、144}

"""
    part = book[beginning:end].strip()
    anchor = r"若 $Y'=V(\frJ)$，则 $\widehat Y=\Spf(\widehat A)$"
    assert part.count(anchor) == 1
    return head + part.replace(anchor, r'\clearpage ' + anchor)
