"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r897')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$A$}{A}-扩张类的群}')
    b=book.index(r'% END continuations/iv0_18_3.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r897:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{18}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{扩张类的群}
\hypertarget{orig:IV.1:59}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r897:0:')+'\n'
