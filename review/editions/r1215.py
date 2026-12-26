"""EGA V-H. Distinguish the typed and corrected assertions on the tangent image. Compute the ramification and fibre lengths at a flex."""
from delta import apply


def revise(book):
    return apply(book, 'r1215')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_families.tex')
    end = book.index('% VH12:centers', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
