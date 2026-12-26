"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1197')


def reader(book):
    a=book.index(r'\egas{23.1.3}{定理（Tate）}')
    b=book.index(r'\egas{23.1.4}{推论}',a)
    t=book[a:b].strip().replace(r'\par\medskip\Needspace{7\baselineskip}\noindent\textbf{译者补证（分离性与有限生成',r'\clearpage\noindent\textbf{译者补证（分离性与有限生成',1)
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1197:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{Tate 定理与主素理想的幂}
\hypertarget{orig:IV.1:214}{}\subsection*{23.1　Tate 定理与主素理想的幂}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1197:0:')+'\n'
