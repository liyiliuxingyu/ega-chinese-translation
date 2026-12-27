"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1365')


def reader(book):
    a=book.index(r'\egap{20.7.1}')
    b=book.index(r'\egap{20.7.10}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1365:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式左可逆与微分模}
\subsection*{20.7　向拓扑环的推广（前九条）}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1365:0:')+'\n'
