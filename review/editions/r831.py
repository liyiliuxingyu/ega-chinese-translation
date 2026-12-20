"""EGA V-H. The marginal definition of ruled varieties, 8.10 to 8.13.."""
from delta import apply


def revise(book):
    return apply(book, 'r831')


def reader(book):
    i=book.index(r'\renewcommand{\newscope}{V-H}')
    j=book.index(r'\renewcommand{\newscope}{V-L}',i)
    t=book[i:j]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append("\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Ocal{\\mathcal O}\n\\def\\F{\\mathcal F}\\def\\G{\\mathcal G}\\def\\N{\\nu}\n\\def\\PD{\\check P}\\def\\Pdual{\\check P}\n\\def\\Ys{Y^{\\mathrm{sing}}}\\def\\Ysing{Y^{\\mathrm{sing}}}\n\\def\\Ds{Y^{\\mathrm{sup\\,sing}}}\\def\\Ysup{Y^{\\mathrm{sup\\,sing}}}\n\\def\\cod{\\operatorname{codim}}\\def\\Sing{\\operatorname{Sing}}\n\\def\\depth{\\operatorname{depth}}\\def\\coprof{\\operatorname{coprof}}\n\\def\\Ass{\\operatorname{Ass}}\\def\\Supp{\\operatorname{Supp}}")
    for label,left,right in [["","用几何的语言来说，这就是下述现象。","（我只用到 $\\Ysing$ 的维数为"],["","\\egas{8.13}","两英本漏页顶插语，且在下确界第一项中漏去 $\\xi$ 的一个下标。}\n\\end{proof}"]]:
        assert t.count(left)==1 and t.count(right)==1,(left,right)
        a=t.rfind('\n',0,t.index(left))+1
        b=t.find('\n',t.index(right,a)+len(right))
        if label: parts.append(r'\subsection*{'+label+'}')
        parts.append(t[a:b].strip())
        parts.append(r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
