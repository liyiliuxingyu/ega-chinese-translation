"""EGA V-H. Separate the short manuscript example from the expanded argument in the upper margin and collate the editorial instructions. Test the marginal use of ruled on products of projective spaces."""
from delta import apply


def revise(book):
    return apply(book, 'r1383')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch107.tex')
    end = book.index(r'% END continuations/v18_batch107.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿文件第 44 页末句及第 45 页至命题（8.13）前。对校藏稿 25 第 47、48 面、IHÉS 第 2.1.4 件第 17、18 面、英译稿第 54、55 面和两种排印英本第 30、31 页。}' + '\n'
    pos = chunk.index('这第二种情形（无论是否在特征零下）')
    a += chunk[pos:chunk.index('\\subsection*{译者补证、例子与订正}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
