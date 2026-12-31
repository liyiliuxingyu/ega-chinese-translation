"""EGA IV.4, homogeneity of generators in Corollary 19.6.4."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1529')


def reader(book):
    a=book.index(r'\egap{19.6.2}',book.index('% BEGIN section16-body.tex'))
    b=book.index('% IV.4，原印212至219',a)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{诱导滤过与生成元}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\section*{诱导滤过与生成元}
\src{210--212}
\renewcommand{\newscope}{IV-19}
\providecommand{\frK}{\mathfrak K}
"""
    return head + book[a:b].strip().replace(r'\par\noindent\textit{译者反例（生成元的齐次性）。}',r'\clearpage\noindent\textit{译者反例（生成元的齐次性）。}')
