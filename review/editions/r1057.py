"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1057')


def reader(book):
    a=book.index(r'\subsection{应用——可分性判据}\hypertarget{heading:0:21.5}{}')
    b=book.index(r'\egas{21.5.3}{注}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1057:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{MacLane 的可分性判据}
\hypertarget{orig:IV.1:164}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1057:0:')+'\n'
