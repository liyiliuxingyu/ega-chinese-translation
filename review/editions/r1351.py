"""EGA V-H. Read the four missing dual signs and the changes to the tangency criterion on the conormal leaf, distinguishing rational contact order from order at an inseparable closed point."""
from delta import apply


def revise(book):
    return apply(book, 'r1351')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch104.tex')
    end = book.index(r'% END continuations/v18_batch104.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿第 37 页至第 38 页第一段末，合编及单行英本第 25、26 页相应部分。前列供对照的式（b），末录本页切空间判据与任意底上对应的补证。}' + '\n'
    pos = chunk.index('\\begin{equation}\n 0\\longrightarrow\\Omega^1_{P/S}(1)')
    a += chunk[pos:chunk.index('（即 $\\Omega^1_{P/S}$', pos)].rstrip() + '\n'
    pos = chunk.index('\\subsection*{奇异零点与切超平面}')
    a += chunk[pos:chunk.index('\\par\\Needspace{5\\baselineskip}事实上还有', pos)].rstrip() + '\n'
    pos = chunk.index('\\par\\medskip\\noindent\\textbf{切空间的对应与奇异零点。}')
    a += chunk[pos:chunk.index('\\par\\medskip\\noindent\\textbf{第 38 页旧证的两处问题。}', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
