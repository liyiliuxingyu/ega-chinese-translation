"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1185')


def reader(book):
    a=book.index(r'\egas{22.7.3}{定理}')
    b=book.index(r'\hypertarget{orig:IV.1:213}{}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1185:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Nagata 判据中子扩张的选取}
\hypertarget{orig:IV.1:211}{}\subsection*{22.7　Nagata 判据中子扩张的选取}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1185:0:')+'\n'
