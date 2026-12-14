"""I 10.9–10.10. Extensions and coherent sheaves on affine formal schemes."""
from delta import apply

def revise(book):
    return apply(book,'r22')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_9.tex')
    j=book.index('% END chapters/ch1_s10_10.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{8}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j]
