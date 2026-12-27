"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1333')


def reader(book):
    a=book.index(r'\egas{1.9.12}{推论}')
    b=book.index(r'\egas{1.9.15}{命题}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1333:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{满态射与可构造拓扑}
\hypertarget{orig:IV.1:246}{}\subsection*{1.9　满态射与可构造拓扑}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1333:0:')+'\n'
