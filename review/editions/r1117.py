"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1117')


def reader(book):
    a=book.index(r'定理（\hyperlink{new:0-IV:22.2.2}{22.2.2}）可推广如下。')
    b=book.index(r'\subsection{应用于某些局部环与其完备化之间的关系}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1117:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{子域族与平方零扩张}
\hypertarget{orig:IV.1:189}{}\subsection*{22.2　子域族与平方零扩张}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1117:0:')+'\n'
