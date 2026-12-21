"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1013')


def reader(book):
    a=book.index(r'\egas{20.7.11}{命题}')
    b=book.index(r'\egap{20.7.16}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1013:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{特征同态的严格性判据和微分模的完备化}
\hypertarget{orig:IV.1:150}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1013:0:')+'\n'
