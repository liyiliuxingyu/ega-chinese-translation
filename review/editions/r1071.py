"""EGA V-H. The opening letter and his reference to the cancelled blow-up proposition. A local description of its schematic image."""
from delta import apply


def revise(book):
    return apply(book, 'r1071')


def reader(book):
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    a = book.index(r'\egasection{超平面截面与锥投影}', book.index('% BEGIN continuations/v18_first_preface.tex'))
    b = book.index('% BEGIN continuations/v18_batch088.tex', a)
    start = book.index('% BEGIN continuations/v19_section10.tex', b)
    c = book.index(r'\hypertarget{leaf:VH:F:59}', start)
    d = book.index(r'\subsection*{译者补证。正则性的含义', c)
    e = book.index(r'\egas{10.3}', d)
    f = book.index('% DOT_IMPORT 18', e)
    g = book.index(r'\subsection*{译者补证。划销命题中的练习}', f)
    h = book.index(r'\subsection*{译者补证。曲线的情形}', g)
    return '\n'.join([
        head,
        book[a:b],
        r'\clearpage\subsection*{说明中所引的爆破命题}',
        r'\source{法稿第 59 页及藏稿 25 第 62 面，藏稿 24 第 71 面和两排印英本第 40 页。另附译者补证}',
        r'\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}',
        book[c:d], book[e:f], book[g:h], r'\par\endgroup',
    ])
