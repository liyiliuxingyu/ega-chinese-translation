"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1125')


def reader(book):
    a=book.index(r'\subsection{关于极大理想平方为零的局部环的有限扩张的预备结果}')
    b=book.index(r'\egas{22.4.4}{命题}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:195}{195}、\hyperlink{orig:IV.1:196}{196}','')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1125:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{3}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{平方零局部环的有限扩张}
\hypertarget{orig:IV.1:193}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1125:0:')+'\n'
