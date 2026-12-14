"""I §9.2–9.3."""
from delta import apply

def revise(book):
    return apply(book, 'r05')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s9_2.tex')
    j=book.index('% END chapters/ch1_s9_3.tex',i)
    return (r"""\setcounter{chapter}{1}
\setcounter{section}{9}
\setcounter{subsection}{1}
\markboth{第一章\quad 概形的语言}{拟凝聚层的补充知识}
""" + book[i:j])
