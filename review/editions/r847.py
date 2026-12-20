"""EGA V-H. Grassmann schemes, domination of quotients and the end of the typescript."""
from delta import apply


def revise(book):
    return apply(book, 'r847')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\n\\def\\Grass{\\operatorname{Grass}}\n\\def\\hc{\\mathscr H\\!om}")
    for label,left,right in [["§11　Grassmann 概形","我们既然经常要用到","不能无条件删掉原稿划去的有限性限制"],["","$\\Grass_n(E)$ 的一个 $S$-值点","这一论证不要求 $\\PP(E)$ 在 $S$ 上拟紧。"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
