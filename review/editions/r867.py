"""EGA V-H. Montpellier 25, leaves 84-86: notation and diagram for conic projection."""
from delta import apply


def revise(book):
    return apply(book, 'r867')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\Grass{\\operatorname{Grass}}\\def\\XQ{\\underline X^{(m)}_{Q(C)}}\\def\\OO{\\mathcal O}")
    for label,left,right in [["§14　锥投影","\\textbf{附记。}\\hypertarget{leaf:VH:E:54}","两英本漏对 13.4 的引用和首对波浪号"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
