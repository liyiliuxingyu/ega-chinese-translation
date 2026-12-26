"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1269')


def reader(book):
    a=book.index(r'\subsection{对先前结果的改进}\hypertarget{heading:IV:1.7}')
    b=book.index(r'\egap{1.7.4}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:237}{237}', '')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1269:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{有限表示与局部同构}
\hypertarget{orig:IV.1:236}{}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1269:0:')+'\n'
