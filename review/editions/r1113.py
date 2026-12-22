"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1113')


def reader(book):
    a=book.index(r'\egas{22.2.6}{定理}')
    b=book.index(r'定理（\hyperlink{new:0-IV:22.2.2}{22.2.2}）可推广如下。',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:190}{190}','')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1113:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{极小维数与典范性}
\hypertarget{orig:IV.1:188}{}\subsection*{22.2　极小维数与典范性}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1113:0:')+'\n'
