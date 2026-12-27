"""EGA V-H. Keep the two orders of the conormal column, the handwritten differential dual and the inconsistent dual on E distinct. Compare the two diagonal maps and identify the actual sign of the projective twist."""
from delta import apply


def revise(book):
    return apply(book, 'r1359')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch104.tex')
    end = book.index(r'% END continuations/v18_batch104.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿第 39 页正合列图至证明末。合编及单行英本第 27 页含注 38、39。先列法稿第 36 页式（a）、（b），附图的另一排法和测试预概形上的验证。}' + '\n'
    pos = chunk.index('\\begin{equation}\n 0\\longrightarrow\\N^\\vee_{X/P}\\longrightarrow')
    a += chunk[pos:chunk.index('（即 $\\Omega^1_{P/S}$', pos)].rstrip() + '\n'
    pos = chunk.index('我们要对这个截面给出另一个解释')
    a += chunk[pos:chunk.index('\\par\\medskip\\Needspace{6\\baselineskip}\n\\noindent\\textbf{译者补证。用扭曲三次曲线', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
