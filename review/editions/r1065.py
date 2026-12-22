"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1065')


def reader(book):
    a=book.index(r'\subsection{扩张的可容许域}\hypertarget{orig:IV.1:167}{}')
    b=book.index(r'% END continuations/iv0_21_6.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1065:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{可容许性缺陷与中间域}

""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1065:0:')+'\n'
