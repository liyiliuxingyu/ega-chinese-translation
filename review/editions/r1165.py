"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1165')


def reader(book):
    a=book.index(r'\subsection{Zariski 雅可比判据}')
    b=book.index(r'特别地，有下列推论。',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1165:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑性的雅可比判据}
\hypertarget{orig:IV.1:205}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1165:0:')+'\n'
