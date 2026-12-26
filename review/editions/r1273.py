"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1273')


def reader(book):
    a=book.index(r'\egap{1.7.4}')
    b=book.index(r'\egap{1.7.7}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1273:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{拟凝聚模的支集与理想幂}
\hypertarget{orig:IV.1:236}{}\subsection*{1.7　拟凝聚模的支集与理想幂}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1273:0:')+'\n'
