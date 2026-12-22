"""EGA V-H. Separate two overprinted capitals, read the abandoned start and indices in 13.4, and put finitely many points with prescribed tangents on a common elementary fibre."""
from delta import apply


def revise(book):
    return apply(book, 'r1103')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_bertini.tex')
    end = book.index(r'% END continuations/v21_section13_remarks.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
