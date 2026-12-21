"""第五章扭子用语与法稿改笔。"""
from delta import apply


def revise(book):
    return apply(book, 'r994')


def reader(book):
    def excerpt(start, end):
        a = book.index(start)
        return book[a:book.index(end, a)].strip() + '\n'

    body = r"""\let\cleardoublepage\clearpage
\raggedbottom
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\setcounter{chapter}{5}\markboth{第五章}{主齐性纤维丛}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}
\noindent\textbf{二次型篇（16.12）译者补证}\par\medskip
"""
    body += excerpt(r'记 $H=\mathrm O(n)_S$，$X=\Isom(E_0,E)$', '% end r622')
    body += r"""\clearpage
\noindent\textbf{二次型篇（16.14）译者补证节录}\par\medskip
"""
    body += excerpt(r'最后处理奇秩。设 $L=\det E$。', r'\par\medskip\Needspace{5\baselineskip}\noindent\textbf{译者补例（三元型与非约化底）。}')
    body += r"""\endgroup
\clearpage
\begingroup
\def\Grass{\operatorname{Grass}}\def\hc{\mathscr H\!om}
\noindent\textbf{超平面截面篇第 11 目译者补证节录}\par\medskip
"""
    body += excerpt(r'若 $E$ 自由、秩为 $r$，$1\le n\le r$，从基中选', '仿射图给出光滑性。')
    body += r"""\endgroup
\par\bigskip
\noindent\textbf{射影丛篇提要节录}\par\medskip
"""
    body += excerpt('本节及以后各节所阐述的结果，有一部分已具有整体性质', r'\hypertarget{leaf:VL:F:152}')
    return body
