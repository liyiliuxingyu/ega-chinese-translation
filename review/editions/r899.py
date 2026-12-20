"""EGA V-H. Recovering the image point from the tangent hyperplane."""
from delta import apply


def revise(book):
    return apply(book, 'r899')


def reader(book):
    start=book.index(r'\renewcommand{\newscope}{V-H}')
    end=book.index(r'\renewcommand{\newscope}{V-L}',start)
    t=book[start:end]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append(r'\subsection*{第 12 目\quad 由切像恢复点}')
    parts.append(r'本校样选录法稿文件第 \hyperlink{leaf:VH:F:72}{72} 页及其上下两页的接续语，并保留译者关于分歧、点的恢复和对偶性的补证。\par\medskip')
    i=t.index(r'\begingroup',t.index('% BEGIN continuations/v20_section12_families.tex'))
    j=t.index(r'\par\endgroup',i)+len(r'\par\endgroup')
    parts.append(t[i:j].strip())
    i=t.index(r'\begingroup',j)
    j=t.index('第一点，无论如何应当写入正文。',i)
    parts.append(r'\par\Needspace{10\baselineskip}\subsection*{固定中心的线性截面族}')
    parts.append(t[i:j].strip()+r'\par\endgroup')
    return '\n'.join(parts)+'\n\\endgroup\n'
