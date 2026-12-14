"""EGA I, §1, including R14, R15 and the concluding §§1.6–1.7."""
from delta import apply

def revise(book):
    return apply(book,'r18')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s1_1.tex')
    j=book.index('% END chapters/ch1_s1_7.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{0}
\markboth{第一章\quad 概形的语言}{仿射概形}
\begin{center}
第一章\quad 原印第80至97页\quad 译校稿 R18\\
\small （1.1.1）至（1.7.5）
\end{center}
""" + book[i:j]
