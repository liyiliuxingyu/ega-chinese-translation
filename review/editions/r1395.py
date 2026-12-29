"""EGA V-H. Collate the ten cancelled lines on the verso of the sheet numbered 51. Separate the exceptional subspace for dimension from the set excluded for geometric reducedness."""
from delta import apply


def revise(book):
    return apply(book, 'r1395')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_14_18.tex')
    end = book.index(r'% END continuations/v19_8_14_18.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{IHÉS 第 2.1.4 件第 25 面，参看第 23、24 面，法稿第 49、50 页及第 25 号稿第 52、53 面。附列作者附记，参校第 24 号稿第 60 面及两排印英本第 34 页。}' + '\n'
    pos = chunk.index('\\par\\medskip\\noindent\\textbf{作者附记。}')
    a += chunk[pos:chunk.index('\\subsection*{译者补证、订正与反例}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
