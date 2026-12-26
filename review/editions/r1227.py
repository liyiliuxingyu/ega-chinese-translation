"""EGA V-H. Read the undeleted transversality conditions and the original pointwise dimensions in the parallel typescript. Test the open curve by projection in the plane."""
from delta import apply


def revise(book):
    return apply(book, 'r1227')


def reader(book):
    first = book.index('% V21-INI-P06:')
    end = book.index(r'% END continuations/v21_section13_initial.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
