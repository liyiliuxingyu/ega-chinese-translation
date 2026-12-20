"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r881')


def reader(book):
    a=book.index(r'\subsection{模的射影维数与内射维数回顾}')
    b=book.index(r'% END continuations/iv0_17_2.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r881:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{17}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{模的射影维数与内射维数}
\hypertarget{orig:IV.1:42}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r881:0:')+'\n'
