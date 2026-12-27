"""EGA V-H. Record both IHES corrections in Theorem 8.7, differentiate dual signs, recover the coordinate in (c) and test the pencil assertion away from properness."""
from delta import apply


def revise(book):
    return apply(book, 'r1363')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch105.tex')
    end = book.index(r'% END continuations/v18_batch105.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿第 39 页末至第 40 页，第 25 号稿第 43 面首段。英本第 27 页末至第 28 页定理（8.7，c）断接处，含注 40。附两处改笔、线性束补例和极化判据。}' + '\n'
    pos = chunk.index('\\subsection*{奇异零点的像与分歧}')
    a += chunk[pos:chunk.index('\\par\\noindent\\emph{证明。}我们已经证明了（a）。', pos)].rstrip() + '\n'
    pos = chunk.index('\\par\\medskip\\Needspace{8\\baselineskip}\n\\noindent\\textbf{译者校记。定理中两处术语的改笔。}')
    a += chunk[pos:chunk.index('\\par\\medskip\\noindent\\textbf{译者补充。超奇异截面的像恰有余维二的例子。}', pos)].rstrip() + '\n'
    pos = chunk.index('\\par\\medskip\\noindent\\textbf{分歧的概形结构与“普通”的含义。}')
    a += chunk[pos:chunk.index('\\par\\medskip\\noindent\\textbf{译者补证（待审）\\quad 特征二时的两个子式理想。}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
