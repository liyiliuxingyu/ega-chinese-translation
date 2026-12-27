"""EGA V-H. Show the twelve-arrow version of the specialized diagram beside the thirteen-arrow version, separating the restored dual and restriction bars from a conjectural denominator and the literal sequence vu."""
from delta import apply


def revise(book):
    return apply(book, 'r1367')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch105.tex')
    end = book.index(r'% END continuations/v18_batch105.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{第 25 号稿第 43 面及 IHÉS 第 2.1.4 件第 13 面。定理（8.7）的证明，附两稿的图（$D^\\prime$）和斜箭头符号核算。旧影本在第 40、41 页之间缺此面。}' + '\n'
    pos = chunk.index('\\par\\noindent\\emph{证明。}我们已经证明了（a）。')
    a += chunk[pos:chunk.index('\\par\\medskip\\noindent\\textbf{译者补充。核与换底。}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
