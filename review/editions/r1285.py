"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1285')


def reader(book):
    a=book.index(r'\egap{1.7.16}')
    b=book.index(r'\egap{1.7.20}',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\medskip\Needspace{6\baselineskip}\noindent\textbf{译者反例（延拓与取直像的区别',r'\clearpage\noindent\textbf{译者反例（延拓与取直像的区别')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1285:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{仿射判据和开浸入的直像}
\hypertarget{orig:IV.1:237}{}\subsection*{1.7　仿射判据和开浸入的直像}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1285:0:')+'\n'
