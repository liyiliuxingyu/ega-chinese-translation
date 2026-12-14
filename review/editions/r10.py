"""I, 10.1–10.3. Formal spectra, morphisms and ideals of definition."""
from delta import apply

def revise(book):
    return apply(book, 'r10')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_1.tex')
    j=book.index('% END chapters/ch1_s10_3.tex',i)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{9}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j]
