"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r717')


def reader(book):
    a=book.index(r'\hypertarget{leaf:VH:M25:1}{}')
    i=book.rindex(r'\noindent',0,a)
    j=book.index('% END continuations/v18_first_preface.tex',a)
    s=book[i:j]
    s=re.sub(r'\\hyperlink\{new:V-H:[\d.]+\}\{([\d.]+)\}',r'\1',s)
    return r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'+'\n'+s
