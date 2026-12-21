"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r997')


def reader(book):
    a=book.index(r'\subsection{非完美性模与特征同态}')
    b=book.index(r'\egas{20.6.11}{定理}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r997:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{非完美性模与扩张的特征同态}
\hypertarget{orig:IV.1:136}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r997:0:')+'\n'
