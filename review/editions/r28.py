"""I 10.13–10.14. Morphisms of finite type and closed immersions."""
from delta import apply

def revise(book):
    return apply(book,'r28')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_13.tex')
    j=book.index('% END chapters/ch1_s10_14.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{12}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j]
