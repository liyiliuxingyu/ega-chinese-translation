"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1293')


def reader(book):
    a=book.index(r'\subsection{有限表示态射与可构造集}\hypertarget{heading:IV:1.8}')
    b=book.index(r'\egas{1.8.4}{定理（Chevalley）}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:240}{240}', '')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1293:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{可构造集与有限表示单态射}

""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1293:0:')+'\n'
