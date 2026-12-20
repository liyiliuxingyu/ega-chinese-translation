"""EGA V-H. Reread the reprise of 6.1 to 9 against Montpellier 25, leaves 70-73."""
from delta import apply


def revise(book):
    return apply(book, 'r855')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\cod{\\operatorname{codim}}\\def\\coprof{\\operatorname{coprof}}\\def\\depth{\\operatorname{depth}}\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\Gr{\\operatorname{Gr}}\\def\\FF{\\mathcal F}\\def\\GG{\\mathcal G}\\def\\Supp{\\operatorname{Supp}}\n\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\Gr{\\operatorname{Gr}}\\def\\Grass{\\operatorname{Grass}}\\def\\Fitt{\\operatorname{Fitt}}\\def\\cod{\\operatorname{codim}}")
    for label,left,right in [["§12　任意线性截面与第 6 至 9 目的推广","\\hypertarget{leaf:VH:E:46}","新条件末字有叠笔"],["","我把下面这道大概还须多费一点心思的练习留给你","句末附 \\emph{a ce proper}"],["","再假设 $f\\colon X\\to P$ 非分歧，且 $X$ 在 $S$ 上光滑","以下取像闭包的余维，有限型条件不可忽略"],["","另一方面，在 $\\Grass^m$ 上方的","不把别的推广一并视为已证"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
