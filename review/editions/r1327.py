"""EGA V-H. Read the six-line note on local quasi-sections in the IHES manuscript. Distinguish S from the corrected base S prime and compare the two dimension bounds. Prove an interpolation variant of IV 17.16.3 (i) at a finite set of points."""
from delta import apply


def revise(book):
    return apply(book, 'r1327')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch099.tex')
    end = book.index(r'% END continuations/v18_batch099.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
