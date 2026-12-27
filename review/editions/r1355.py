"""EGA V-H. Collate the bracketed and crossed-out versions of the jet argument on leaf 38. Recover the arrow to S while distinguishing the base of the first principal parts by a local calculation."""
from delta import apply


def revise(book):
    return apply(book, 'r1355')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch104.tex')
    end = book.index(r'% END continuations/v18_batch104.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    pos = 0
    a += chunk[pos:chunk.index('\\source{法稿文件第', pos)].rstrip() + '\n'
    a += '\\source{法稿第 38 页自“事实上”至末，合编及单行英本第 26 页含注 36、37。附旧证的订正、反例及相对主部的计算。}' + '\n'
    pos = chunk.index('\\par\\Needspace{5\\baselineskip}事实上还有')
    a += chunk[pos:chunk.index('\\hypertarget{leaf:VH:F:39}', pos)].rstrip() + '\n'
    pos = chunk.index('\\par\\medskip\\noindent\\textbf{第 38 页旧证的两处问题。}')
    a += chunk[pos:chunk.index('\\par\\endgroup', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
