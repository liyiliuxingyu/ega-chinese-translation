"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r905')


def reader(book):
    a=book.index(r'\subsection{拓扑环的情形}')
    b=book.index(r'% END continuations/iv0_18_5.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r905:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{18}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{拓扑环的情形}
\hypertarget{orig:IV.1:66}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r905:0:')+'\n'
