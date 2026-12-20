"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r845')


def reader(book):
    a=book.index(r'\section{\texorpdfstring{$M$}{M}-正则序列')
    b=book.index(r'\hypertarget{orig:IV.1:17}{}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:17}{17}', '')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r845:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{14}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{正则序列与拟正则序列}
\hypertarget{orig:IV.1:12}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r845:0:')+'\n'
