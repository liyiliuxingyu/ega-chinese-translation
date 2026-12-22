"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1037')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$p$-基与形式光滑性}{p-基与形式光滑性}}')
    b=book.index(r'\hypertarget{orig:IV.1:159}{}',a)
    t=book[a:b].strip()
    t=re.sub(r'(?m)^\\src\{.*$',lambda _:r'\src{\hyperlink{orig:IV.1:157}{157}、\hyperlink{orig:IV.1:158}{158}}',t)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1037:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{由基元的像构造截面}
\hypertarget{orig:IV.1:157}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1037:0:')+'\n'
