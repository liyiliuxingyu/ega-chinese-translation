"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1121')


def reader(book):
    a=book.index(r'\subsection{应用于某些局部环与其完备化之间的关系}')
    b=book.index(r'\subsection{关于极大理想平方为零的局部环的有限扩张的预备结果}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1121:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000\widowpenalty=10000\clubpenalty=10000
\markboth{第 0 章（续）　预备知识}{局部环与完备化}

""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1121:0:')+'\n'
