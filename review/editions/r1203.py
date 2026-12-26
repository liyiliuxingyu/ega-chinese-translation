"""EGA V-H. Read the missing minus one in the citation of 8.2 from IHES 2.1.7. Prove the codimension bound for all positive dimension jumps and show sharpness by blowups."""
from delta import apply


def revise(book):
    return apply(book, 'r1203')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_degeneracy.tex')
    end = book.index('% VH12:8.4-8.6', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
