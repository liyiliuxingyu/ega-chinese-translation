"""EGA V-H. The typed 2 underlying m+1, new readings of the blind carbon and the Fitting scheme of the singular stratum."""
from delta import apply


def revise(book):
    return apply(book, 'r967')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_extensions.tex')
    end = book.index(r'% END continuations/v20_section12_degeneracy.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
