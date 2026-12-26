"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1189')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:213}{}')
    b=book.index(r'\section{日本环}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/iv0_22_7.tex')].strip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1189:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Nagata 判据的限制及例子的完备化}
\subsection*{22.7　Nagata 判据的限制及例子的完备化}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1189:0:')+'\n'
