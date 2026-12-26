"""EGA V-H. Collate two forms of the hypotheses in 2.4 and 2.6. Check the divisor on a nonreduced space and the printed subscripts."""
from delta import apply


def revise(book):
    return apply(book, 'r1275')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch088.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\par\\bigskip\\Needspace{11', pos)].rstrip() + '\n'
    a += '\\noindent\\textbf{泛超平面截面的研究（续）}\\par\\smallskip' + '\n'
    pos = chunk.index('\\egas{2.3}{推论}')
    a += chunk[pos:].rstrip() + '\n'
    return a
