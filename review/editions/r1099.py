"""EGA V-H. Collate the cancelled fibre formula and the condition preceding Serre’s condition, and test the converse using Veronese embeddings."""
from delta import apply


def revise(book):
    return apply(book, 'r1099')


def reader(book):
    first = book.index(r'% BEGIN continuations/v20_section12_extensions.tex')
    end = book.index(r'% END continuations/v20_section12_degeneracy.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
