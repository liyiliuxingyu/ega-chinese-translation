"""EGA V-H. Track the immersion hypothesis through the variants, distinguish the two index ranges, and test the generic linear combination in the residue field and on the incidence locus."""
from delta import apply


def revise(book):
    return apply(book, 'r1283')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch089.tex')
    end = book.index(r'% END continuations/v18_batch089.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第 \\hyperlink{leaf:VH:F:10}', pos)].rstrip() + '\n'
    pos = chunk.index('\\subsec{几何性质（英编者所加标题）}')
    a += chunk[pos:].rstrip() + '\n'
    return a
