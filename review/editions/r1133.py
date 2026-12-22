"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1133')


def reader(book):
    a=book.index(r'\egap{22.4.5}')
    b=book.index(r'\egas{22.4.7}{命题}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1133:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{特征同态与截面之差}
\hypertarget{orig:IV.1:196}{}\subsection*{22.4　特征同态与截面之差}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1133:0:')+'\n'
