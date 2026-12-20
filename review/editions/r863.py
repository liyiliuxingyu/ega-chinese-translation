"""EGA V-H. Reread the proof of 13.3 and comments 13.4 with Montpellier 25, leaves 79-83."""
from delta import apply


def revise(book):
    return apply(book, 'r863')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\Grass{\\operatorname{Grass}}\\def\\cod{\\operatorname{codim}}\n\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\\def\\AA{\\mathbf A}\\def\\an{\\mathrm{an}}")
    for label,left,right in [["§13　引理（13.3）的证明与（13.4）诸附注","还得证明引理 \\hyperlink{new:V-H:13.3}{13.3}","保留原作者的问法，见\\hyperlink{note:VH:13:counter}"],["注（13.4）","\\noindent a）我们已经指出，$k$ 完美的假设","这里 $n=\\dim U$，结论只涉及同胚。"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
