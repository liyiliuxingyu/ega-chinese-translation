"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1305')


def reader(book):
    a=book.index(r'\egas{1.8.6}{推论}')
    b=book.index(r'\hypertarget{orig:IV.1:241}{}\egas{1.8.7}{命题}',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\medskip\Needspace{6\baselineskip}\noindent\textbf{译者补证与反例（泛点与其开邻域',r'\clearpage\noindent\textbf{译者补证与反例（泛点与其开邻域')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1305:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{泛纤维非空与模层的支集}
\hypertarget{orig:IV.1:240}{}\subsection*{1.8　泛纤维非空与模层的支集}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1305:0:')+'\n'
