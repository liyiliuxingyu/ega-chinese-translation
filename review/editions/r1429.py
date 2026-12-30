"""EGA III.2, limits of kernels and the correction to Lemma 7.4.7.2."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1429')


def reader(book):
    first = book.index(r'\egas{7.4.7}{命题}\hypertarget{cov:3:7.4.7}')
    end = book.index('% end r198', first)
    second = book.index(r'\egap{7.5.1}\hypertarget{cov:3:7.5.1}', end)
    last = book.index(r'\par\Needspace{12\baselineskip}'+'\n'+r'\egas{7.5.2}', second)
    errata = next(line for line in book.splitlines() if r'\hypertarget{ErrIV:A747}' in line)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{III-2}
\markboth{第三卷第二分册　第三章}{各阶的核与完备化}
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{4}
\section*{各阶的核与完备化}
\src{57}
"""
    mid = r"""
\par\medskip\Needspace{10\baselineskip}
\noindent\textit{下接第 7.5 小节首段。}\par
\setcounter{subsection}{5}
\src{58}
"""
    tail = r"""
\par\medskip\Needspace{5\baselineskip}
\noindent\textbf{作者勘误（清单三 A 部节录）}\quad 第四章第四分册第 345 页。\par\nobreak
\def\Typo#1{\noindent\textbf{（#1）}\quad}
"""
    return head + book[first:end].strip() + mid + book[second:last].strip() + tail + errata
