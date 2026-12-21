"""EGA V-H. Unramified maps and the degree of the conormal projection."""
from delta import apply


def revise(book):
    return apply(book, 'r923')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{第 8 目\quad 对偶超曲面与非分歧态射}')
    excerpt(r'% V18 integration from immutable Dot batch 106:',r'% END continuations/v18_batch106.tex')
    return '\n'.join(parts) + '\n\\endgroup\n'
