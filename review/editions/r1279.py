"""EGA V-H. Recheck the five local properties, the argument with associated points, and the unstruck variant of the geometric caution."""
from delta import apply


def revise(book):
    return apply(book, 'r1279')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch089.tex')
    end = book.index(r'% END continuations/v18_batch089.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第 \\hyperlink{leaf:VH:F:10}', pos)].rstrip() + '\n'
    a += '\\noindent\\textbf{泛超平面截面的研究（续）}\\par\\smallskip' + '\n'
    pos = chunk.index('\\egas{2.8}{命题}')
    a += chunk[pos:chunk.index('\\subsec{几何性质（英编者所加标题）}', pos)].rstrip() + '\n'
    a += '\\endgroup' + '\n'
    return a
