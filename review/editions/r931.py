"""EGA V-H. The differential diagram, signs of maximal minors and base change."""
from delta import apply


def revise(book):
    return apply(book, 'r931')


def reader(book):
    a = book.index(r'% BEGIN continuations/v18_batch105.tex')
    b = book.index(r'% END continuations/v18_batch105.tex', a)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[a:b]
