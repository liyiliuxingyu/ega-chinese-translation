"""I §9 including the corrections from R02 and R05."""
from delta import apply

def revise(book):
    return apply(book,'r07')

def reader(book):
    i = book.index('% BEGIN chapters/ch1_s9_1.tex')
    j = book.index('% END chapters/ch1_s9_6.tex',i)
    return (r"""\setcounter{chapter}{1}
\setcounter{section}{8}
\markboth{第一章\quad 概形的语言}{拟凝聚层的补充知识}
""" + book[i:j])
