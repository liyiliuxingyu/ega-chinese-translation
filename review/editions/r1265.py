"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1265')


def reader(book):
    a=book.index(r'\subsection{有限表示态射}\hypertarget{heading:IV:1.6}')
    b=book.index(r'\subsection{对先前结果的改进}\hypertarget{heading:IV:1.7}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1265:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{有限表示态射}
\hypertarget{orig:IV.1:234}{}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1265:0:')+'\n'
