"""EGA V-H. Check cancelled qualifications to the characteristic zero argument, the old numbering and the projective line criterion."""
from delta import apply


def revise(book):
    return apply(book, 'r1139')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch107.tex')
    end = book.index(r'% END continuations/v18_batch107.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
