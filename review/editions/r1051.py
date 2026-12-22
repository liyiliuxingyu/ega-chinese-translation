"""EGA V-H. Follow both joins of the interpolated leaf, rectify the English section symbols, and locate the finite etale locus."""
from delta import apply


def revise(book):
    return apply(book, 'r1051')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch104.tex')
    end = book.index(r'% END continuations/v18_batch106.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    cut = book.index(r'% BEGIN continuations/v18_batch106.tex', first)
    return head + '\n' + book[first:cut] + '\\clearpage\n' + book[cut:end]
