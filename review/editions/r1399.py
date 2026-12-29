"""EGA V-H. Retain both lacunae. Test the manuscript hint on uniqueness in the proper geometrically integral case by a family of free actions on smooth plane curves."""
from delta import apply


def revise(book):
    return apply(book, 'r1399')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section9.tex')
    end = book.index(r'% END continuations/v19_section9.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    chunk = book[first:end]
    a = head + '\n'
    a += '\\begingroup' + '\n'
    a += '\\source{法稿第 55 页末。对读第 25 号稿第 58 面、第 24 号稿第 67 面、两排印英本第 38 页和 IHÉS 第 2.1.5 件第 3 面。以下两处缺文照旧，补证另列。}' + '\n'
    pos = chunk.index('结合（\\hyperlink{new:V-H:8.18}{8.18}），我们得到一个')
    a += chunk[pos:chunk.index('\\subsection*{译者补证。由现有各条能推出的结果}', pos)].rstrip() + '\n'
    a += '\\subsection*{译者补证。由现有各条能推出的结果}' + '\n'
    pos = chunk.index('\\hypertarget{note:VH:9:consequence}')
    a += chunk[pos:chunk.index('\\par\\endgroup', pos)].rstrip() + '\n'
    a += '\\par\\endgroup' + '\n'
    return a
