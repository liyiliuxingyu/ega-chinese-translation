"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r969')


def reader(book):
    a=book.index(r'\section{导子与微分}')
    b=book.index(r'\subsection{导子的函子性质}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r969:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{导子与代数扩张}
\hypertarget{orig:IV.1:116}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r969:0:')+'\n'
