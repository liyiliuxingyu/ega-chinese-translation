"""EGA V-H. Read the margin of (8.8) and compare the typescript of (8.7)-(8.8)."""
from delta import apply


def revise(book):
    return apply(book, 'r887')


def reader(book):
    start=book.index(r'\renewcommand{\newscope}{V-H}')
    end=book.index(r'\renewcommand{\newscope}{V-L}',start)
    t=book[start:end]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append(r'\subsection*{译者校记\quad 蒙彼利埃异本与（8.8）的假设}')
    parts.append(r'本校样选录篇首校记、（8.7）的陈述、（8.8）至（8.9）证明前的文字、仅假设非分歧时的反例和第 15 目开头。证明全文及补证见合订本。')
    i=t.index(r'\par\Needspace{18\baselineskip}')
    j=t.index(r'\newpage',i)
    parts.append(t[i:j].strip())
    parts.append(r'\clearpage\subsection*{§8\quad 浸入与非分歧}')
    parts.append("\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Ocal{\\mathcal O}\n\\def\\F{\\mathcal F}\\def\\G{\\mathcal G}\\def\\N{\\nu}\n\\def\\PD{\\check P}\\def\\Pdual{\\check P}\n\\def\\Ys{Y^{\\mathrm{sing}}}\\def\\Ysing{Y^{\\mathrm{sing}}}\n\\def\\Ds{Y^{\\mathrm{sup\\,sing}}}\\def\\Ysup{Y^{\\mathrm{sup\\,sing}}}\n\\def\\cod{\\operatorname{codim}}\\def\\Sing{\\operatorname{Sing}}\n\\def\\depth{\\operatorname{depth}}\\def\\coprof{\\operatorname{coprof}}\n\\def\\Ass{\\operatorname{Ass}}\\def\\Supp{\\operatorname{Supp}}")
    parts.append(r'\def\Spec{\operatorname{Spec}}')
    i=t.index(r'\egas{8.7}')
    j=t.index(r'\par\noindent\emph{证明。}',i)
    parts.append(t[i:j].strip())
    i=t.index(r'\egas{8.8}')
    j=t.index(r'\begin{proof}[原证明]',i)
    parts.append(t[i:j].strip())
    parts.append(r'\par\Needspace{7\baselineskip}\subsection*{译者补证节选}')
    i=t.index(r'\par\medskip\noindent\textbf{仅假设非分歧时的反例。}')
    j=t.index(r'\endgroup',i)
    parts.append(t[i:j].strip())
    parts.append(r'\clearpage')
    i=t.index(r'\Needspace{11\baselineskip}\egasection{§15')
    j=t.index(r'\end{equation}',i)+len(r'\end{equation}')
    parts.append(t[i:j].strip()+r'\par\endgroup')
    return '\n'.join(parts)+'\n\\endgroup\n'
