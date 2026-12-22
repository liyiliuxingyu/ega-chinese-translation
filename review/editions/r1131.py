"""EGA V-H. Distinguish the two codimension bounds, recover crossed text and overprinted modules, and check the conormal calculation."""
from delta import apply


def revise(book):
    return apply(book, 'r1131')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch102.tex')
    end = book.index(r'% END continuations/v18_batch104.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
