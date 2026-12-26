"""EGA V-H. Collate all 21 arrows in the IHES incidence diagram and distinguish the two generic points and the universal section."""
from delta import apply


def revise(book):
    return apply(book, 'r1267')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_first_preface.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = chunk.index('\\egasection{说明}')
    a += chunk[pos:chunk.index('% BEGIN continuations/v18_batch088.tex', pos)].rstrip() + '\n'
    a += '\\par\\bigskip' + '\n'
    pos = chunk.index('% BEGIN continuations/v18_batch088.tex')
    a += chunk[pos:chunk.index('\\par\\bigskip\\Needspace{11', pos)].rstrip() + '\n'
    a += '\\noindent\\textbf{关联概形与普遍截面}\\par\\smallskip' + '\n'
    pos = chunk.index('\\hypertarget{leaf:VH:M25:7}')
    a += chunk[pos:chunk.index('\\subsection*{译者补证与反例\\quad 相对除子函子的参数}', pos)].rstrip() + '\n'
    a += '\\endgroup' + '\n'
    return a
