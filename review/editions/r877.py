"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r877')


def reader(book):
    a=book.index(r'\section{正则环}\hypertarget{heading:0:17}{}')
    b=book.index(r'% END continuations/iv0_17_1.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r877:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{16}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{正则局部环与正则参数系}
\hypertarget{orig:IV.1:39}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r877:0:')+'\n'
