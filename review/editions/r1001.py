"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1001')


def reader(book):
    a=book.index(r'\egas{20.6.11}{定理}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:144}{144}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1001:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{特征同态与非完美性模的传递性}
\hypertarget{orig:IV.1:140}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1001:0:')+'\n'
