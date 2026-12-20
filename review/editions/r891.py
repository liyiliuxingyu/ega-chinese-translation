"""EGA V-H. The folio shared by (10.4) and Grassmannians."""
from delta import apply


def revise(book):
    return apply(book, 'r891')


def reader(book):
    start=book.index(r'\renewcommand{\newscope}{V-H}')
    end=book.index(r'\renewcommand{\newscope}{V-L}',start)
    t=book[start:end]
    parts=[r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']
    parts.append(r'\subsection*{第 10 目与第 11 目之间}')
    parts.append(r'本校样选录（10.4）及其补证、第 11 目开头对 Grassmann 函子的说明和 Plücker 闭浸入的补证。法稿第 \hyperlink{leaf:VH:F:60}{60} 页恰在这两目之间，与蒙彼利埃藏稿 25 第 \hyperlink{leaf:VH:M25:63}{63} 页相应。')
    parts.append(r'\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}')
    i=t.index(r'\egas{10.4}')
    j=t.index(r'\subsection*{译者补证。划销命题中的练习}',i)
    parts.append(t[i:j].strip())
    i=t.index(r'\subsection*{译者补证。曲线的情形}',j)
    j=t.index(r'\par\endgroup',i)
    parts.append(t[i:j].strip()+r'\par\endgroup')
    i=t.index(r'\egasection{§11',j)
    j=t.index(r'若 $E$ 为有限表示，则 $\Grass_n(E)$ 也如此。',i)
    parts.append(t[i:j].strip())
    i=t.index(r'\subsection*{译者补证与订正}',j)
    j=t.index(r'\par\medskip\noindent\textbf{有限表示与换底。}',i)
    parts.append(t[i:j].strip()+r'\par\endgroup')
    return '\n'.join(parts)+'\n\\endgroup\n'
