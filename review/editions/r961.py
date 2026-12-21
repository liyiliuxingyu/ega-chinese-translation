"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r961')


def reader(book):
    a=book.index(r'\subsection{Cohen 代数与\texorpdfstring{$p$}{p}-环及其在完备局部环结构上的应用}')
    b=book.index(r'% END continuations/iv0_19_8.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r961:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Cohen 代数与完备局部环}
\hypertarget{orig:IV.1:109}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r961:0:')+'\n'
