"""EGA V-H. The centre of a linear system and the start of Artin’s theorem: Montpellier 25, leaves 73-78."""
from delta import apply


def revise(book):
    return apply(book, 'r859')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\Grass{\\operatorname{Grass}}\\def\\Gr{\\operatorname{Gr}}\\def\\cod{\\operatorname{codim}}\n\\def\\PP{\\mathbf P}\\def\\Grass{\\operatorname{Grass}}\\def\\XQ{X_Q^{(n-1)}}\\def\\YQ{Y_Q^{(n-1)}}\\def\\TQ{T_Q^{(n-1)}}")
    for label,left,right in [["§12　通过固定中心的线性截面","至于\\hyperlink{heading:VH:10}{第 10 目}","按一般的光滑圆锥曲线来试已不成立"],["§13　初等态射与 M. Artin 定理","\\egas{13.1}{定义}","句末右旁有一墨记。"],["","证明的想法是用 $X$ 与 $P$ 中的线性子簇","本为插文，又划去。两英本未收。"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
