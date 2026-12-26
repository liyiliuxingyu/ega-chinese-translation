"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1181')


def reader(book):
    a=book.index(r'\subsection{Nagata 雅可比判据}')
    b=book.index(r'\egas{22.7.3}{定理}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1181:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Nagata 雅可比判据}
\hypertarget{orig:IV.1:209}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1181:0:')+'\n'
