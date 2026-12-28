"""EGA V-H. Collate the two openings of Corollary 8.8, the three local changes to the etale condition, the direction of the codimension inequality and the missing implications. Test the inequality on plane conics."""
from delta import apply


def revise(book):
    return apply(book, 'r1371')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch106.tex')
    end = book.index(r'% END continuations/v18_batch106.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿文件第 41 页至第 42 页开头，据第 25 号稿第 43、44 面及 IHÉS 第 2.1.4 件第 13、14 面核推论（8.8）及证明首段。另参英译打字稿第 49、50 面和两种排印英本第 28、29 页。}' + '\n'
    pos = chunk.index('\\egas{8.8}{推论}')
    a += chunk[pos:chunk.index('\\egas{8.9}{推论}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
