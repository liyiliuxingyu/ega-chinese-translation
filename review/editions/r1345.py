"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1345')


def reader(book):
    a=book.index(r'\egas{1.10.3}{命题}')
    b=book.index(r'% END continuations/v28_iv1_10.tex',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\medskip\Needspace{7\baselineskip}\noindent\textbf{译者补证与反例（两种拓扑',r'\clearpage\noindent\textbf{译者补证与反例（两种拓扑')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1345:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{10}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{开态射与一般化点}
\hypertarget{orig:IV.1:249}{}\subsection*{1.10　开态射与一般化点}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1345:0:')+'\n'
