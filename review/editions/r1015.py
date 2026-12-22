"""EGA V-H. Variant readings of the pencil theorem and a quadratic fibre with inseparable residue field."""
from delta import apply


def revise(book):
    return apply(book, 'r1015')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section10.tex')
    end = book.index(r'% END continuations/v19_section10.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
