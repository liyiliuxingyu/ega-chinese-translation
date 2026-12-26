"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1213')


def reader(book):
    a=book.index(r'\egas{23.2.4}{命题}')
    b=book.index(r'\egas{23.2.7}{命题（Y. Mori）}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1213:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{约化后的稳定与根式态射}
\hypertarget{orig:IV.1:218}{}\subsection*{23.2　约化后的稳定与根式态射}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1213:0:')+'\n'
