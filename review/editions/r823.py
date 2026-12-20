"""EGA V-H. Transcriptions of manuscript 25 and the citation of Poonen.."""
from delta import apply


def revise(book):
    return apply(book, 'r823')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\AA{\\mathbf A}\\def\\an{\\mathrm{an}}\n\\def\\Grass{\\operatorname{Grass}}\\def\\XQ{\\underline X^{(m)}_{Q(C)}}\\def\\OO{\\mathcal O}\n\\def\\Grass{\\operatorname{Grass}}\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Xe{\\widetilde X(C_\\eta)}\\def\\Qe{Q(C_\\eta)}\\def\\pe{p_{C_\\eta}}")
    for label,left,right in [["（13.4）d）一般基底上的变式","V21-REM006","V21-REM007"],["译者补证所用的有限域定理","B.~Poonen","B.~Poonen"],["第 14 目的等同和图","我们要\\hypertarget{leaf:VH:E:55}","V22-GEO006"],["命题及原证","\\egas{14.1}","V22-FIB009"],["译者补证的维数条件","在 a）中另假设各 $X_i\\to P$","对各分支取最大值"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
