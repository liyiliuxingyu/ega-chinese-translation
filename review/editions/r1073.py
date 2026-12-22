"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1073')


def reader(book):
    a=book.index(r'\subsection{可容许性判据}\hypertarget{heading:0:21.8}{}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:174}{174}、\hyperlink{orig:IV.1:175}{175}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1073:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{可容许性判据与向下滤过的假设}
\hypertarget{orig:IV.1:171}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1073:0:')+'\n'
