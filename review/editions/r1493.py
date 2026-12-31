"""EGA IV.4, successive quotients and the preadic topology in author correction B15."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1493')


def reader(book):
    a = book.index(r'\egas{17.11.5}{命题}')
    b = book.index(r'\Needspace',a)
    c = book.index(r'\Corr{15}{$0_{\mathrm{IV}}$')
    d = book.index(r'\Corr{16}',c)
    i = book.index(r'\egas{22.2.7}{注}')
    j = book.index('（ii）即使',i)
    first = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{开浸入与完备化}
\setcounter{chapter}{4}
\setcounter{section}{17}
\setcounter{subsection}{11}
\section*{开浸入与完备化}
\src{85}
\renewcommand{\newscope}{IV-17}
"""
    second = r"""\clearpage
\markboth{第四章两分册对读}{形式光滑性的拓扑条件}
\section*{清单三 B 第 15 项与第零章}
\def\Corr#1#2{\par\noindent\textbf{（$\mathrm{Err}_{\mathrm{IV}}$，#1）}#2\quad\ignorespaces}
\noindent\textit{第四分册原印第 348 页}\par
"""
    third = r"""\par\bigskip
\renewcommand{\newscope}{0-IV}
\noindent\textit{第一分册原印第 189 页，已按该项改读}\par
"""
    return first + book[a:b].strip() + '\n' + second + book[c:d].strip() + '\n' + third + book[i:j].strip()
