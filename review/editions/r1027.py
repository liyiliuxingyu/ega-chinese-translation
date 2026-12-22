"""EGA V-H. The family with fixed centre and inseparability at the generic critical value in all dimensions at least two."""
from delta import apply


def revise(book):
    return apply(book, 'r1027')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_families.tex')
    end = book.index(r'% END continuations/v20_section12_families.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
