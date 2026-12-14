"""I 10.11–10.12. Coherent sheaves and adic morphisms of formal preschemes."""
from delta import apply

def revise(book):
    return apply(book,'r25')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_11.tex')
    j=book.index('% END chapters/ch1_s10_12.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{10}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j]
