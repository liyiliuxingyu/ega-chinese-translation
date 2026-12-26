"""EGA V-H. Compare the numbers 20 and 23, the two arrows, and the missing dual signs. Test the undualized version already for degree one."""
from delta import apply


def revise(book):
    return apply(book, 'r1263')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch088.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\hypertarget{leaf:VH:M25:7}', pos)].rstrip() + '\n'
    pos = chunk.index('\\subsection*{译者补证与反例\\quad 相对除子函子的参数}')
    a += chunk[pos:chunk.index('\\egasection{§2\\quad 泛超平面截面的研究', pos)].rstrip() + '\n'
    a += '\\endgroup' + '\n'
    return a
