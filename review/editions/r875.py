"""EGA V-H. Differentials of conic projections and three diagrams in Montpellier 25."""
from delta import apply


def revise(book):
    return apply(book, 'r875')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\Grass{\\operatorname{Grass}}\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Xe{\\widetilde X(C_\\eta)}\\def\\Qe{Q(C_\\eta)}\\def\\pe{p_{C_\\eta}}\\def\\Tg{\\underline T}\\def\\Cg{\\underline C}")
    for label,left,right in [["§14　锥投影的微分性质","锥投影还有更精细的性质","\\text{子预概形}\\bigl(\\Grass^m(P)\\bigr).\n\\]"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
