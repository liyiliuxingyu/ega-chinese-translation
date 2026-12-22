"""EGA V-H. Recover cancelled words in the duality argument, distinguish overprinted letters, and check separability over the smooth locus."""
from delta import apply


def revise(book):
    return apply(book, 'r1135')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch106.tex')
    end = book.index(r'% END continuations/v18_batch106.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
