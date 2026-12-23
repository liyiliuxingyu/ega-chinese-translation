"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1161')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:205}{}（ii）推论')
    b=book.index(r'\subsection{Zariski 雅可比判据}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/iv0_22_5b.tex')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1161:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑点集的开性}
\subsection*{22.5　形式光滑点集的开性}
\noindent\textbf{注（22.5.10）（续）。}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1161:0:')+'\n'
