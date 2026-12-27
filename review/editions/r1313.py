"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1313')


def reader(book):
    a=book.index(r'\subsection{pro-可构造集与 ind-可构造集}\hypertarget{heading:IV:1.9}')
    b=book.index(r'\egas{1.9.3}{命题}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:243}{243}', '')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1313:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{谱的像与滤过归纳极限}
\hypertarget{orig:IV.1:241}{}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1313:0:')+'\n'
