"""EGA I §7 with the author's amendment from EGA II and cited works."""
from delta import apply

def revise(book):
    return apply(book,'r24')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s7_1.tex')
    j=book.index('% END chapters/ch1_s7_4.tex',i)
    a=book.index(r'\bibitem[10]{b10}')
    b=book.index(r'\bibitem[12]{b12}',a)
    c=book.index(r'\item[（I，7.3.8）]')
    d=book.index(r'\begin{description}',c)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{6}
\markboth{第一章\quad 概形的语言}{有理映射}
\begin{center}
第一章\quad 原印第155至164页\quad 译校稿 R24\\
\small （7.1.1）至（7.4.7）
\end{center}
""" + book[i:j] + r"""
\clearpage
\section*{附录\quad 第二卷《勘误与增补》清单一节录}
\src{第二卷，221—222}
\begin{description}[leftmargin=7em]
""" + book[c:d] + r"""
\let\chapter\section
\renewcommand{\bibname}{本节引用的第一卷参考文献}
\begin{thebibliography}{99}
""" + book[a:b] + r"\end{thebibliography}"
