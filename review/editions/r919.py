"""EGA V-H. Connectedness for all hyperplane sections."""
from delta import apply


def revise(book):
    return apply(book, 'r919')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{第 6 目\quad 任意超平面截面的连通性}')
    excerpt(r'\source{法稿文件第 \hyperlink{leaf:VH:F:24}{24} 页第 6 目题',r'\par\endgroup')
    return '\n'.join(parts) + '\n\\endgroup\n'
