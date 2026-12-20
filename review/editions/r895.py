"""EGA V-H. Regularity, general linear sections and degrees of parameters."""
from delta import apply


def revise(book):
    return apply(book, 'r895')


def reader(book):
    start=book.index(r'\renewcommand{\newscope}{V-H}')
    end=book.index(r'\renewcommand{\newscope}{V-L}',start)
    t=book[start:end]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append(r'\subsection*{第 12 目\quad 线性截面与多截面}')
    parts.append(r'本校样选录法稿第 \hyperlink{leaf:VH:F:69}{69} 页及上页接入的文字，另附译者关于换基、局部选取和参数次数的补证。\par\medskip')
    parts.append(r'\def\OO{\mathcal O}\def\PP{\mathbf P}\def\Gr{\operatorname{Gr}}\def\FF{\mathcal F}\def\GG{\mathcal G}\def\Supp{\operatorname{Supp}}\def\depth{\operatorname{depth}}')
    i=t.index('然而，一般说来，我们在第 19 节')
    j=t.index(r'\par\medskip\noindent\textbf{（\hyperlink{new:V-H:5.3}',i)
    parts.append(t[i:j].strip())
    i=t.index(r'\hypertarget{leaf:VH:E:46}',j)
    j=t.index(r'\subsection*{译者补证与订正}',i)
    parts.append(r'\par\Needspace{9\baselineskip}\subsection*{由连通性到超额维数}')
    parts.append(t[i:j].strip())
    a=t.index('我把下面这道大概还须多费一点心思的练习',j)
    b=t.index(r'\hypertarget{leaf:VH:F:70}',a)
    parts.append(t[a:b].strip())
    k=t.index(r'\par\medskip\noindent\textbf{超额维数与正则性。}',j)
    parts.append(t[j:k].strip())
    return '\n'.join(parts)+'\n\\endgroup\n'
