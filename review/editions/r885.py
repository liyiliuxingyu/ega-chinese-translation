"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r885')


def reader(book):
    a=book.index(r'\subsection{正则环的上同调理论}')
    b=book.index(r'% END continuations/iv0_17_3.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r885:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{17}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{正则环的上同调理论}
\hypertarget{orig:IV.1:46}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r885:0:')+'\n'
