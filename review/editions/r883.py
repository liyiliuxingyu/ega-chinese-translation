"""EGA V-H. Restore eighty-one manuscript page destinations."""
from delta import apply


def revise(book):
    return apply(book, 'r883')


def reader(book):
    start=book.index(r'\renewcommand{\newscope}{V-H}')
    end=book.index(r'\renewcommand{\newscope}{V-L}',start)
    t=book[start:end]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append(r'\subsection*{译者校记\quad 两份藏稿的页界}')
    parts.append(r'''本校样选录三处跨页文字。页次按文件计，蒙彼利埃藏稿的题页列为第一页。下方的页号链接到相应文字。旧法稿有裁边、脱页和重复扫描，与馆藏页次之间没有统一的差数。''')
    parts.append(r'''\par\medskip\noindent
第 8 目中，藏稿 25 第 \hyperlink{leaf:VH:M25:42}{42} 页承第 41 页末的括注。藏稿 24 第 \hyperlink{leaf:VH:M24:49}{49} 页起于定理（8.7）。藏稿 25 第 \hyperlink{leaf:VH:M25:43}{43} 页补旧法稿第 40 与 41 页间的缺叶，第 \hyperlink{leaf:VH:M25:44}{44} 页从像的闭包接续。藏稿 24 第 \hyperlink{leaf:VH:M24:50}{50} 页以询问旁注的文字起首。''')
    parts.append(r'''\par\medskip\noindent
第 12 目中，旧法稿第 \hyperlink{leaf:VH:F:69}{69} 页与藏稿 25 第 \hyperlink{leaf:VH:M25:71}{71} 页同从正则性与所选基无关接起。''')
    parts.append(r'\subsection*{§8\quad 由切空间到像的闭包}')
    parts.append("\\def\\PP{\\mathbf P}\\def\\OO{\\mathcal O}\\def\\Ocal{\\mathcal O}\n\\def\\F{\\mathcal F}\\def\\G{\\mathcal G}\\def\\N{\\nu}\n\\def\\PD{\\check P}\\def\\Pdual{\\check P}\n\\def\\Ys{Y^{\\mathrm{sing}}}\\def\\Ysing{Y^{\\mathrm{sing}}}\n\\def\\Ds{Y^{\\mathrm{sup\\,sing}}}\\def\\Ysup{Y^{\\mathrm{sup\\,sing}}}\n\\def\\cod{\\operatorname{codim}}\\def\\Sing{\\operatorname{Sing}}\n\\def\\depth{\\operatorname{depth}}\\def\\coprof{\\operatorname{coprof}}\n\\def\\Ass{\\operatorname{Ass}}\\def\\Supp{\\operatorname{Supp}}")
    a=t.index('还在做这番高深的句法练习之前')
    b=t.index(r'\egas{8.8}',a)
    c=t.index(r'\end{enumerate}',b)+len(r'\end{enumerate}')
    # Each source fragment supplies its own local macros and groups.
    a=t.rindex('% BEGIN continuations/v18_batch105.tex',0,b)
    parts.append(t[a:c]+r'\par\endgroup')
    parts.append(r'\par\Needspace{9\baselineskip}\subsection*{§12\quad 正则性与基的选取}')
    parts.append("\\def\\OO{\\mathcal O}\\def\\PP{\\mathbf P}\n\\def\\Grass{\\operatorname{Grass}}\\def\\Gr{\\operatorname{Gr}}\n\\def\\FF{\\mathcal F}\\def\\codim{\\operatorname{codim}}\n\\def\\FF{\\mathcal F}\\def\\GG{\\mathcal G}\n\\def\\Supp{\\operatorname{Supp}}\\def\\depth{\\operatorname{depth}}")
    a=t.rfind('\n',0,t.index('的那番议论可以照用'))+1
    b=t.index('换基与检验位置。',a)
    c=t.index('\n\n',t.index('即（',b))
    parts.append(t[a:c].strip()+r'\par')
    return '\n'.join(parts)+'\n\\endgroup\n'
