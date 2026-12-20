"""EGA V-H. Final leaves of Montpellier 25 and a nonclosed exceptional set."""
from delta import apply


def revise(book):
    return apply(book, 'r879')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\Pa{\\underline P}\\def\\Xa{\\underline X}\\def\\Za{\\underline Z}\\def\\fa{\\underline f}\\def\\tr{\\operatorname{tr}}")
    for label,left,right in [["§15　前述若干结果的公理化","我主要想到的是","此段不列入假设。"],["§15　微分条件及结语","还须给图 \\hyperref[diag:VH:15:D]","这里讨论的是参数集，须同关联预概形中的闭集"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
