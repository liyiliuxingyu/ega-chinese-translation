"""EGA V-H. Read the cancelled form of 8.13, check the two dimension bounds and identify all divisorial components of the exceptional locus."""
from delta import apply


def revise(book):
    return apply(book, 'r1147')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch108.tex')
    end = book.index(r'% END continuations/v18_batch108.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
