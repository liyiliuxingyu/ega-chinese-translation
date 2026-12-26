"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1209')


def reader(book):
    a=book.index(r'\subsection{诺特局部整环的整闭包}')
    b=book.index(r'\egas{23.2.4}{命题}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:219}{219}', '', 1)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1209:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{几何单支性与约化后的单射}
\hypertarget{orig:IV.1:217}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1209:0:')+'\n'
