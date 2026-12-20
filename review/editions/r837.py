"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r837')


def reader(book):
    a=book.index(r'\egas{14.1.11}')
    b=book.index(r'\subsection{链条件}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r837:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{14}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{闭子集的余维数}
\hypertarget{orig:IV.1:8}{}\src{\hyperlink{orig:IV.1:8}{8}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r837:0:')+'\n'
