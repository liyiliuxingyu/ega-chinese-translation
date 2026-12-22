"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1109')


def reader(book):
    a=book.index(r'\egap{22.2.4}')
    b=book.index(r'\egas{22.2.6}{定理}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:189}{189}','')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1109:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{带标记的局部代数}
\hypertarget{orig:IV.1:186}{}\subsection*{22.2　带标记的局部代数}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1109:0:')+'\n'
