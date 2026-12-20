"""EGA V-H. Linear systems, marginal additions and the uniqueness of a singularity."""
from delta import apply


def revise(book):
    return apply(book, 'r839')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\Sym{\\operatorname{Sym}}\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}")
    for label,left,right in [["","\\subsection*{（8.18）以后关于线性系的讨论}","最后几段 Bertini 式的讨论"],["§9　更换射影浸入","\\egap{9.1}","这里是改写建议。"],["","\\egas{9.3}","这正说明（c）中还须注意平面的例外"],["同（8.18）与（9.2）的联系","结合（\\hyperlink{new:V-H:8.18}{8.18}），我们得到一个","平面二次曲线的\\hyperlink{note:VH:8:18check}"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
