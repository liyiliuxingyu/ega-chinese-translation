"""I 10.15 and the bibliography ending volume I."""
from delta import apply

def revise(book):
    return apply(book,'r31')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s10_15.tex')
    j=book.index('% END chapters/ch1_s10_15.tex',i)
    k=book.index('% BEGIN bibliography.tex')
    q=book.index('% END bibliography.tex',k)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{10}
\setcounter{subsection}{14}
\markboth{第一章\quad 概形的语言}{形式概形}
""" + book[i:j] + r"""
\let\cleardoublepage\clearpage\backmatter
""" + book[k:q]
