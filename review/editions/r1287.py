"""EGA V-H. Transcribe the three IHES calculation sheets, distinguish the two incidence conditions, and check the dimension of each flag variety."""
from delta import apply


def revise(book):
    return apply(book, 'r1287')


def reader(book):
    first = book.index('% VH12:rank')
    end = book.index(r'% END continuations/v20_section12_degeneracy.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
