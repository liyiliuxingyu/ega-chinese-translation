"""第一卷原印第 80 至 103 页和原目录的页码定位。"""
from delta import apply


def revise(book):
    return apply(book, 'r904')


def reader(book):
    a = book.index('% BEGIN chapters/ch1_s1_1.tex')
    body = book[a:book.index('% EGA I | 原印 104 | 文件页 103', a)]
    c = book.index(r'\hyperlink{heading:1:1}{\textbf{§1\quad 仿射概形}}&')
    toc = book[c:book.index(r'\textbf{§3\quad 预概形的积}&', c)]
    return r"""\let\cleardoublepage\clearpage
\setcounter{chapter}{1}
\setcounter{section}{0}
\markboth{第一章}{仿射概形与预概形}
""" + body + r"""
\clearpage
\noindent\textbf{原目录第 226 页节录}\par
\begin{longtable}{@{}p{.78\linewidth}r@{}}
""" + toc + r"""\end{longtable}
"""
