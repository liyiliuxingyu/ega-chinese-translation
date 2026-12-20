"""EGA V-H. Reading of 8.14 to 8.18 in Montpellier manuscripts 24 and 25.."""
from delta import apply


def revise(book):
    return apply(book, 'r835')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\PD{P^\\vee}\\def\\depth{\\operatorname{depth}}\\def\\codim{\\operatorname{codim}}")
    for label,left,right in [["","\\egas{8.14}","原题为 \\emph{Remords}"],["","\\egas{8.16}","法稿括号前有退字，注意中"],["","\\egas{8.18}","关于深度条件见\\hyperlink{note:VH:8:18dim}"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
