"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1029')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$p$-生成系与 $p$-基}{p-生成系与 p-基}}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:156}{156}、\hyperlink{orig:IV.1:157}{157}}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1029:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{特征、标量扩张与微分}
\src{\hyperlink{orig:IV.1:154}{154}、\hyperlink{orig:IV.1:155}{155}、\hyperlink{orig:IV.1:156}{156}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1029:0:')+'\n'
