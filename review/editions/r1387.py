"""EGA V-H. Translate the separate unnumbered worksheet about Serre conditions. Distinguish lifting along a section from a global assertion and test the choice of ambient component."""
from delta import apply


def revise(book):
    return apply(book, 'r1387')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch103.tex')
    end = book.index(r'% END continuations/v18_batch103.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{IHÉS 第 2.1.4 件第 19 面。对读同件第 6、7 面、法稿第 34、35 页、藏稿 25 第 36、37 面、英译稿第 42、43 面和两种排印英本第 24 页。}' + '\n'
    pos = chunk.index('\\egas{8.5}{推论}')
    a += chunk[pos:chunk.index('\\subsection*{译者补证}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
