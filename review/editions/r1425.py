"""EGA III.2, exactness, the Jacobson radical and the defect of length additivity."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1425')


def reader(book):
    first = book.index(r'\egas{7.2.7}{命题}\hypertarget{cov:3:7.2.7}')
    end = book.index('% end r190', first)
    second = book.index(r'\egas{7.3.5}{命题}\hypertarget{cov:3:7.3.5}', end)
    last = book.index(r'\par\Needspace{9\baselineskip}'+'\n'+r'\egas{7.3.6}', second)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{III-2}
\markboth{第三卷第二分册　第三章}{左阿廷环上的正合性判据}
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{2}
\section*{左阿廷环上的正合性判据}
\src{47、48}
"""
    mid = r"""
\par\medskip\Needspace{12\baselineskip}
\noindent\textit{下接同节命题（7.3.5）。}\par
\setcounter{subsection}{3}
\src{50、51}
"""
    return head + book[first:end].strip() + mid + book[second:last].strip()
