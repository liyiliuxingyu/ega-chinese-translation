"""EGA V-H. Read the marginal description of U by a unique quadratic singular point. Check properness and the degree of a bitangent, collate four old references and distinguish the determinant from the module of differentials."""
from delta import apply


def revise(book):
    return apply(book, 'r1379')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch107.tex')
    end = book.index(r'% END continuations/v18_batch107.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿文件第 43 页附注（8.10）至第 44 页末。据藏稿 25 第 46、47 面及 IHÉS 第 2.1.4 件第 16、17 面核对。参看英译稿第 52 至 54 面及两种排印英本第 30 页。}' + '\n'
    pos = chunk.index('\\egas{8.10}{附注}')
    a += chunk[pos:chunk.index('\\hypertarget{leaf:VH:F:45}{}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
