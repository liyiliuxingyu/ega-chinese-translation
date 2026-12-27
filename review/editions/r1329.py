"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1329')


def reader(book):
    a=book.index(r'\egas{1.9.9}{推论}')
    b=book.index(r'\egas{1.9.12}{推论}',a)
    t=book[a:b].strip()
    t=re.sub(r'(?m)^\\src\{[^\n]*\}\n','',t)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1329:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{在各点的闭包上检验 ind-可构造性}
\hypertarget{orig:IV.1:246}{}\subsection*{1.9　点的闭包与可构造性}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1329:0:')+'\n'
