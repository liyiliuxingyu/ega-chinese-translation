"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r989')


def reader(book):
    a=book.index(r'\egas{20.5.7}{定理}')
    b=book.index(r'\egap{20.5.11}',a)
    t=book[a:b].strip()

    t=t.replace(r'\hypertarget{orig:IV.1:133}{}','')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r989:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{微分模的传递性、形式平展和局部化}
\hypertarget{orig:IV.1:131}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r989:0:')+'\n'
