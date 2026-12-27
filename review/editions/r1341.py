"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1341')


def reader(book):
    a=book.index(r'\subsection{对开态射的应用}')
    b=book.index(r'\egas{1.10.3}{命题}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:250}{250}','')
    t=t.replace(r'\par\medskip\Needspace{6\baselineskip}\noindent\textbf{译者补证（内点',r'\clearpage\noindent\textbf{译者补证（内点')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1341:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{内点与局部有限表示态射的像}

""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1341:0:')+'\n'
