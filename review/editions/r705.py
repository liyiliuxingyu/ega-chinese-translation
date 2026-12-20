"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r705')


def reader(book):
    i=book.index('% BEGIN continuations/v18_batch105.tex')
    j=book.index(r'\egas{8.8}',i)
    k=book.index(r'\end{enumerate}',j)+len(r'\end{enumerate}')
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+book[i:k]+r'\par\endgroup'+'\n'
