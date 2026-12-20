"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r909')


def reader(book):
    a=book.index(r'\section{形式光滑代数与 Cohen 环}')
    b=book.index(r'\subsection{形式满态射与形式单态射}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r909:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{18}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}

""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r909:0:')+'\n'
