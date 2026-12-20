"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r809')


def reader(book):
    i=book.index(r'% BEGIN continuations/v21_section13_remarks.tex')
    j=book.index(r'\par\medskip\noindent\textbf{译者反例。有限表示仍不足以推出 d）。}',i)
    k=book.index(r'\par\medskip\noindent\textbf{复拓扑。}',j)
    a=book.index(r'\par\medskip\noindent d）',i)
    b=book.index(r'\par\medskip\noindent e）',a)
    return (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}\def\AA{\mathbf A}'
            '\n'+r'\egas{13.4}{注（节录）}'+'\n'+book[a:b]+book[j:k]+r'\par\endgroup'+'\n')
