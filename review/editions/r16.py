"""I §10.6 and list 1, p. 222."""
from delta import apply

def revise(book):
    return apply(book,'r16')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_6.tex')
    j=book.index('% END chapters/ch1_s10_6.tex',i)
    k=book.index(r'\item[（I，10.6.3）]')
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{5}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j] + r"""
\section*{勘误与增补（清单一节选）}
\noindent 第二卷原印第222页
\begin{description}
""" + book[k:book.index('\n',k)] + '\n\\end{description}\n'
