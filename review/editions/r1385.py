"""EGA III.1, the Jacobson radical and the local criteria for flatness."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1385')


def reader(book):
    start = book.index(r'\section{平坦模的补充知识}')
    end = book.index(r'\subsection{局部环的平坦扩张的存在性}', start)
    clause = next(t for t in book.splitlines() if r'\hypertarget{errIIIA:0:10.2.7}' in t)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第三卷第一分册　第零章}{平坦模的补充知识}
\setcounter{chapter}{0}
\setcounter{section}{9}
\hypertarget{orig:III.1:17}{}
\def\typo#1#2{\par\noindent\textbf{（#1）}\quad#2\par}
"""
    err = r"""
\par\medskip
\section*{勘误与增补（清单二）}
\noindent 第三卷第二分册第 86 页，连续页码 218。以下选录 A 部的一项。
\par\smallskip
"""
    return head + book[start:end].strip() + '\n' + err + clause
