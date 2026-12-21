"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r925')


def reader(book):
    a=book.index(r'\subsection{形式光滑代数}')
    b=book.index(r'\egas{19.3.6}{命题}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r925:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑代数}
\hypertarget{orig:IV.1:79}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r925:0:')+'\n'
