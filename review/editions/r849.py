"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r849')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:17}{}')
    b=book.index(r'\subsection{\texorpdfstring{$\F$}{F}-正则序列}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r849:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{15}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{换底与商滤过}
\noindent\textbf{第 15 节　正则序列（续）}\par
\noindent\textbf{（15.1.12）注（续）}\par
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r849:0:')+'\n'
