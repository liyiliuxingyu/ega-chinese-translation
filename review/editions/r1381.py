"""EGA I, the neighbourhoods of a closed subset of Spec A."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1381')


def reader(book):
    def extract(start,end):
        a = book.index(start)
        return book[a:book.index(end,a)].strip()
    a = book.index(r'\egastatement{1.1.15}{命题}')
    z = book.index('% end r1381',a)
    statement = book[a:z].strip()
    clause = next(s for s in book.splitlines() if r'\hypertarget{errIIIA:1:1.1.15}' in s)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第一卷　仿射概形}{闭集的邻域}
\setcounter{chapter}{1}
\section*{素谱中闭集的唯一邻域}
\src{83}
\def\typo#1#2{\par\noindent\textbf{（#1）}\quad#2\par}
"""
    err = r"""
\par\medskip
\section*{勘误与增补（清单二）}
\noindent 第三卷第二分册第 85 页，连续页码 217。以下选录 A 部的一项。
\par\smallskip
"""
    ref = r"""
\par\medskip
\section*{第零章中的定义}
\src{12}
\setcounter{chapter}{0}
"""
    text = head + statement + '\n' + err + clause + '\n' + ref + extract(r'\egapar{1.1.2}',r'\subsection{分式模与分式环}')
    return text.replace(r'\egapar{1.1.2}',r'\hypertarget{pick:1381:1.1.2}{}\egapar{1.1.2}').replace('{para:0:1.1.2}', '{pick:1381:1.1.2}')
