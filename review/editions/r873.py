"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r873')


def reader(book):
    a=book.index(r'\subsection{Cohen--Macaulay模}')
    b=book.index(r'\section{正则环}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r873:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{16}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Cohen--Macaulay 模}
\hypertarget{orig:IV.1:36}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r873:0:')+'\n'
