"""EGA V-H. Elementary fibrations, neighbourhoods and compactifications."""
from delta import apply


def revise(book):
    return apply(book, 'r911')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{初等态射、好邻域与曲线的完备化}')
    parts.append(r'本校样选录定义（13.1）、定理（13.2）及其证明的开头，至扩大奇异点集为止。下附译者对引文的核对及归纳、正规化和反例的说明。')
    excerpt(r'\egas{13.1}', r'\par\endgroup')
    return '\n'.join(parts) + '\n\\endgroup\n'
