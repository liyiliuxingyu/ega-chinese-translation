"""EGA I, adic and preadic topologies."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1377')


def reader(book):
    def extract(a,z):
        i = book.index(a)
        return book[i:book.index(z,i)].strip()
    def line(a):
        return next(s for s in book.splitlines() if s.startswith(a))
    hd = r"""\let\cleardoublepage\clearpage\raggedbottom
\setcounter{chapter}{0}
\markboth{第一卷　进拓扑与预进拓扑}{第一卷　进拓扑与预进拓扑}
\section*{进制环与预进制环}
\src{62}
"""
    a = extract(r'\egastatement{7.1.8}{推论}',r'\egastatement{7.1.10}{命题}')
    ix = '\n'.join(line(s) for s in (r'进制环；$\frJ$-',r'预进制环；$\frJ$-',r'$\frJ$-进拓扑\textsuperscript{1}'))
    a += r"""
\par\medskip\noindent\textbf{原术语索引选页}
\src{219、224}
\begin{center}
\begin{tabular}{@{}ll@{}}
\toprule
""" + ix + r"""
\bottomrule
\end{tabular}
\end{center}
""" + line(r'\noindent\textsuperscript{1}\textbf{作者原注。}请注意，我们的用语')
    b = (r'\clearpage\setcounter{chapter}{1}\section*{纤维的底空间}\src{117}'+'\n'+
         extract(r'\egastatement{3.6.1}{命题}',r'\egapar{3.6.2}'))
    c = r"""
\clearpage
\section*{同一环上的两种拓扑}
\src{187}
\noindent\textbf{（10.5.3）后原文首句。}""" + extract('尚不能确定每个形式预概形都具有定义理想。','不过有下述命题。') + r"""

\noindent\textit{以下选自（10.5.5）之后的译者增补。}
""" + extract('% begin r1000','% end r1000')
    d = r"""
\clearpage\section*{截断模上的离散拓扑}
\src{203}
\noindent\textit{（10.10.5）证明的最后一步。这里 $A_n=A/\frJ^{n+1}$，条件 a) 指层的凝聚性。}
\par
""" + extract(r'最后证 a) 蕴含 b)。视为 $\OO_{\frX}$-模层',r'\egastatement{10.10.6}{推论}')
    buf = '\n'.join([hd,a,b,c,d,''])
    for k in ('7.1.8','7.1.9'):
        tag = r'\egastatement{'+k+'}'
        buf = buf.replace(tag,r'\par\hypertarget{pick:1377:'+k+'}{}'+tag,1)
        buf = buf.replace('{para:0:'+k+'}', '{pick:1377:'+k+'}')
    return buf
