"""EGA III.1, the two corrections on p. 133 and the connectedness of the exceptional fibre."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1401')


def reader(book):
    first = book.index(r'\egastatement{4.3.6}{定义}', book.index('% ---- BEGIN c3_s04b.tex ----'))
    end = book.index(r'\egastatement{4.3.8}{注记}',first)
    second = book.index(r'\egastatement{4.3.13}{命题}', end)
    last = book.index('% ---- END c3_s04b.tex ----',second)
    errata = next(line for line in book.splitlines() if r'\hypertarget{errata:III:4.3.6}' in line)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第三章}{单支局部环与连通性}
\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{3}
\section*{单支局部环与连通性}
\src{132、133}
\def\typo#1#2{\par\noindent\textbf{（#1）}\quad#2\par}
"""
    mid = r"""
\par\medskip\noindent\textit{下接同节命题（4.3.13）。}\par
\src{135}
"""
    tail = r"""
\par\smallskip\noindent\textbf{勘误与增补（清单二 A 部节录）}\quad 第 86 页，连续页码 218。\par\nobreak
"""
    return head + book[first:end].strip() + mid + book[second:last].strip() + tail + errata
