"""EGA V-H. Corollaries 8.8 and 8.9, and the opening of 8.10.."""
from delta import apply


def revise(book):
    return apply(book, 'r827')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Ocal{\\mathcal O}\n\\def\\F{\\mathcal F}\\def\\G{\\mathcal G}\\def\\N{\\nu}\n\\def\\PD{\\check P}\\def\\Pdual{\\check P}\n\\def\\Ys{Y^{\\mathrm{sing}}}\\def\\Ysing{Y^{\\mathrm{sing}}}\n\\def\\Ds{Y^{\\mathrm{sup\\,sing}}}\\def\\Ysup{Y^{\\mathrm{sup\\,sing}}}\n\\def\\cod{\\operatorname{codim}}\\def\\Sing{\\operatorname{Sing}}\n\\def\\depth{\\operatorname{depth}}\\def\\coprof{\\operatorname{coprof}}\n\\def\\Ass{\\operatorname{Ass}}\\def\\Supp{\\operatorname{Supp}}")
    for label,left,right in [["","\\egas{8.8}","\\dim T=\\dim\\Ysing=r-1.\n\\]"],["","\\egas{8.10}","又把 $g(y)$ 印成 $g(y)'$。"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
