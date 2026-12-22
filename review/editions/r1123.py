"""EGA V-H. Identify dconnexe, the deleted ensemble and non vides, and the boundaries of the crossed tensor expression."""
from delta import apply


def revise(book):
    return apply(book, 'r1123')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch093.tex')
    end = book.index(r'% END continuations/v18_batch094.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
