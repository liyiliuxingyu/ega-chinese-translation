"""EGA V-H. Collate section 12 through the comments on 5.7 with Montpellier 25, leaves 66-70."""
from delta import apply


def revise(book):
    return apply(book, 'r851')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\n\\def\\Grass{\\operatorname{Grass}}\\def\\Gr{\\operatorname{Gr}}\n\\def\\FF{\\mathcal F}\\def\\codim{\\operatorname{codim}}\n\\def\\FF{\\mathcal F}\\def\\GG{\\mathcal G}\n\\def\\Supp{\\operatorname{Supp}}\\def\\depth{\\operatorname{depth}}")
    for label,left,right in [["§12　将前述结果推广到线性截面","\\textbf{记号补充。}","后者甚至不必平坦"],["","命题 \\hyperlink{new:V-H:2.1}{2.1} 可以原样移用","“证明也基本不变”是作者的判断"],["","对 \\hyperlink{new:V-H:3.1}{3.1}，在假设","维数替换的必要性和连通性指标见"],["","的那番议论可以照用","法稿“定理”一词有覆打。本句是作者的推广指示"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
