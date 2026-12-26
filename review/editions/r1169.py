"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1169')


def reader(book):
    a=book.index(r'\egas{22.6.3}{推论}')
    b=book.index(r'\egas{22.6.5}{推论}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1169:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{余法模的有限生成性}
\hypertarget{orig:IV.1:206}{}\subsection*{22.6　余法模的有限生成性}
特别地，有下列推论。
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1169:0:')+'\n'
