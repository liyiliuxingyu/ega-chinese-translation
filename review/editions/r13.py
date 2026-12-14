"""I, 10.4–10.5 and list 1, p. 222, I 10.5.4."""
from delta import apply

def revise(book):
    return apply(book,'r13')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_4.tex')
    j=book.index('% END chapters/ch1_s10_5.tex',i)
    k=book.index(r'\item[（I，10.5.4）]')
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{3}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j] + r"""
\section*{勘误与增补（清单一节选）}
\noindent 第二卷原印第222页
\begin{description}
""" + book[k:book.index('\n',k)] + '\n\\end{description}\n'
