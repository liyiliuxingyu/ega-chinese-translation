"""EGA V-H. Collate both French headings and the missing exterior powers. Check finiteness and smoothness at a local section of the Grassmannian."""
from delta import apply


def revise(book):
    return apply(book, 'r1179')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section11.tex')
    end = book.index(r'% END continuations/v19_section11.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
