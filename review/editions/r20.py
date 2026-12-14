"""EGA I, §2, with v99 readings checked against §§2.1–2.5 and R01."""
from delta import apply

def revise(book):
    return apply(book,'r20')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s2_1.tex')
    j=book.index('% END chapters/ch1_s2_5.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{1}
\markboth{第一章\quad 概形的语言}{预概形与预概形态射}
\begin{center}
第一章\quad 原印第97至104页\quad 译校稿 R20\\
\small （2.1.1）至（2.5.5）
\end{center}
""" + book[i:j]
