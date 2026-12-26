"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1229')


def reader(book):
    a=book.index(r'\section{相对有限性条件。预概形中的可构造集}')
    b=book.index(r'\subsection{拟分离态射}\hypertarget{heading:IV:1.2}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1229:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{0}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{拟紧态射}
\hypertarget{orig:IV.1:224}{}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1229:0:')+'\n'
