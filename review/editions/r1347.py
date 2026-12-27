"""EGA V-H. Compare the two systems of conormal notation on the leaf after 8.6 and distinguish the projectivization from the embedding by computing its tautological line on a twisted cubic."""
from delta import apply


def revise(book):
    return apply(book, 'r1347')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch104.tex')
    end = book.index(r'% END continuations/v18_batch104.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿第 36 页，合编及单行英本第 25 页相应部分。另校第 25 号稿第 38 面、第 24 号稿第 43 至 44 面及 IHÉS 第 2.1.4 件第 8 面。以下先印本页正文与划销段，继印与嵌入有关的补证。}' + '\n'
    pos = chunk.index('\\subsection*{余法模与射影子丛}')
    a += chunk[pos:chunk.index('\\subsection*{奇异零点与切超平面}', pos)].rstrip() + '\n'
    a += '\\par\\medskip\\noindent\\textit{〔下接译者对法稿第 39 页的补证末段及本次补例。〕}\\par' + '\n'
    pos = chunk.index('复合为零时，万有直线落在')
    a += chunk[pos:chunk.index('\\par\\medskip\\noindent\\textbf{译者补充。常秩的情形', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
