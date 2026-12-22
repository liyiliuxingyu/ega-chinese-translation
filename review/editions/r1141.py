"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1141')


def reader(book):
    a=book.index(r'\egas{22.4.8}{注}')
    b=book.index(r'\subsection{几何正则代数与形式光滑代数}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/iv0_22_4b.tex')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1141:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{模去素数与特征同态}
\hypertarget{orig:IV.1:200}{}\subsection*{22.4　模去素数与特征同态}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1141:0:')+'\n'
