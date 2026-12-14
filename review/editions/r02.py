"""I §9.1 and the corresponding correction in III, part 2."""
from delta import apply

def revise(book):
    return apply(book, 'r02')

def reader(book):
    i = book.index('% BEGIN chapters/ch1_s9_1.tex')
    j = book.index('% END chapters/ch1_s9_1.tex',i)
    return (r"""\setcounter{chapter}{1}
\setcounter{section}{8}
\markboth{第一章\quad 概形的语言}{拟凝聚层的张量积}
""" + book[i:j])
