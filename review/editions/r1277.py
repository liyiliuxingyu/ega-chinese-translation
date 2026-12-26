"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1277')


def reader(book):
    a=book.index(r'\egap{1.7.7}')
    b=book.index(r'\egap{1.7.10}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1277:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{有限型拟凝聚模的延拓}
\hypertarget{orig:IV.1:236}{}\subsection*{1.7　有限型拟凝聚模的延拓}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1277:0:')+'\n'
