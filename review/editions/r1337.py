"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1337')


def reader(book):
    a=book.index(r'\egas{1.9.15}{命题}')
    b=book.index(r'\subsection{对开态射的应用}',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\medskip\Needspace{7\baselineskip}\noindent\textbf{译者补证（第 ',r'\clearpage\noindent\textbf{译者补证（第 ')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1337:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{可构造拓扑上的环层}
\hypertarget{orig:IV.1:247}{}\subsection*{1.9　可构造拓扑上的环层}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1337:0:')+'\n'
