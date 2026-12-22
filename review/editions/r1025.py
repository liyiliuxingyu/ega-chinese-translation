"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1025')


def reader(book):
    a=book.index(r'\egap{20.7.20}')
    b=book.index(r'\subsection{\texorpdfstring{$p$-生成系与 $p$-基}{p-生成系与 p-基}}',a)
    t=book[a:b].strip()
    t=re.sub(r'(?m)^\\src\{.*$',lambda _:r'\src{\hyperlink{orig:IV.1:153}{153}}',t)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1025:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{余法同态的稠密像}
\hypertarget{orig:IV.1:153}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1025:0:')+'\n'
