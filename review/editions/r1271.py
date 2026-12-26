"""EGA V-H. Identify the letter overwritten in Proposition 2.2 and compute the image of the generic hyperplane in coordinates."""
from delta import apply


def revise(book):
    return apply(book, 'r1271')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch088.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\par\\bigskip\\Needspace{11', pos)].rstrip() + '\n'
    pos = chunk.index('\\egasection{§2\\quad 泛超平面截面的研究')
    a += chunk[pos:chunk.index('\\egas{2.3}{推论}', pos)].rstrip() + '\n'
    a += '\\endgroup' + '\n'
    return a
