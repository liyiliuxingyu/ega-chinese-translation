"""EGA V-H. The diagram on the restored leaf, the disputed dimension and the two determinantal presentations."""
from delta import apply


def revise(book):
    return apply(book, 'r959')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch105.tex')
    end = book.index(r'% END continuations/v18_batch106.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
