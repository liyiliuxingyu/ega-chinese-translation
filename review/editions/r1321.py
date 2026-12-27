"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1321')


def reader(book):
    a=book.index(r'\egas{1.9.4}{定义}')
    b=book.index(r'\egas{1.9.6}{例}',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\medskip\Needspace{7\baselineskip}\noindent\textbf{译者补证（在任意预概形上判别',r'\clearpage\noindent\textbf{译者补证（在任意预概形上判别')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1321:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{pro-可构造集的仿射表示}
\hypertarget{orig:IV.1:243}{}\subsection*{1.9　pro-可构造集与 ind-可构造集（续）}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1321:0:')+'\n'
