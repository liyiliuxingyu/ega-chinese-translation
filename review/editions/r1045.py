"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1045')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$p$-基与非完美性模}{p-基与非完美性模}}')
    b=book.index(r'\egas{21.3.5}{命题}',a)
    t=book[a:b].strip().removesuffix('不过有如下命题。')
    t=re.sub(r'(?m)^\\src\{.*$',lambda _:r'\src{\hyperlink{orig:IV.1:160}{160}、\hyperlink{orig:IV.1:161}{161}}',t)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1045:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{非完美性模与平坦性}
\hypertarget{orig:IV.1:160}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1045:0:')+'\n'
