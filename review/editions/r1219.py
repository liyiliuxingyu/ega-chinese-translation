"""EGA V-H. Confirm the overwritten references 8.3 and Q(Z), recover the short handwritten alternative, and check the degree of the reduced discriminant in characteristic two."""
from delta import apply


def revise(book):
    return apply(book, 'r1219')


def reader(book):
    first = book.index('% VH12:centers')
    end = book.index(r'% END continuations/v20_section12_families.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
