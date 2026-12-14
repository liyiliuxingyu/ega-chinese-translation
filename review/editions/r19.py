"""I 10.7–10.8. Products and completions."""
from delta import apply

def revise(book):
    return apply(book,'r19')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_7.tex')
    j=book.index('% END chapters/ch1_s10_8.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{6}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j]
