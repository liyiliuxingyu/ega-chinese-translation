"""EGA V-H. Read the marginal note on the largest open set of monomorphisms. Verify the proper case, test the missing hypothesis on an open plane quartic and recover the weaker dimension argument."""
from delta import apply


def revise(book):
    return apply(book, 'r1375')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch106.tex')
    end = book.index(r'% END continuations/v18_batch106.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿文件第 42 页至第 43 页推论（8.8）证明末。据藏稿 25 第 45、46 面和 IHÉS 第 2.1.4 件第 15、16 面核对。参看英译稿第 50 至 52 面及两种排印英本第 29、30 页。}' + '\n'
    pos = chunk.index('\\par\\medskip\\noindent\\textbf{原证明。}\n（i）和（i~bis）显然等价。')
    a += chunk[pos:chunk.index('\\subsection*{译者补证与假设的范围}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
