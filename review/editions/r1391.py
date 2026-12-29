"""EGA V-H. Account for both marginal notices about a missing preceding page and collate the two recensions of Proposition 8.13. Bound the parameter locus of higher dimensional contact and exhibit equality."""
from delta import apply


def revise(book):
    return apply(book, 'r1391')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch108.tex')
    end = book.index(r'% END continuations/v18_batch108.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿文件第 45 页（8.13）至第 46 页同项证明及划销稿。对校藏稿 25 第 48、49 面、IHÉS 第 2.1.4 件第 18、20 面、英译稿第 55 面和两种排印英本第 31 页。}' + '\n'
    pos = chunk.index('\\egas{8.13}{命题}')
    a += chunk[pos:chunk.index('\\subsection*{译者补证与反例}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
