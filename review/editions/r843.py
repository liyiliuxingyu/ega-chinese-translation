"""EGA V-H. Pencils, blow-ups and the cancelled proposition."""
from delta import apply


def revise(book):
    return apply(book, 'r843')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\codim{\\operatorname{codim}}\n\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\n\\def\\Gr{\\operatorname{Gr}}\\def\\Bl{\\operatorname{Bl}}")
    for label,left,right in [["§10　超平面截面束与爆破所得簇的纤维化","\\egap{10.1}","这是几何应用中经常用到的一件事实"],["","\\egap{10.2}","这是不是他的本意。"],["","\\egas{10.3}","“二次的”不排除特征二的野分歧。"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
