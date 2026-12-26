"""EGA V-H. Transcribe the marginal cross-reference to variation of rank and check the abandoned dimension formula. Compute the Fitting ideal and length in the 3-by-2 example over any field."""
from delta import apply


def revise(book):
    return apply(book, 'r1211')


def reader(book):
    first = book.index('% VH12:rank')
    end = book.index(r'% END continuations/v20_section12_degeneracy.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
