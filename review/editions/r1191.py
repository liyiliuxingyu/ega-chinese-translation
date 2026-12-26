"""EGA V-H. Collate the point closure bar and the inequalities in 2.1-2.18 against IHES 2.1.7. Distinguish simultaneous genericity from linear independence of separately generic hyperplanes."""
from delta import apply


def revise(book):
    return apply(book, 'r1191')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_extensions.tex')
    end = book.index('% VH12:3-4', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
