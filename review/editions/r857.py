"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r857')


def reader(book):
    a=book.index(r'\section{诺特局部环中的维数与深度}')
    b=book.index(r'\subsection[诺特半局部环的维数]',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r857:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{15}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{环和模的维数}
\hypertarget{orig:IV.1:22}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r857:0:')+'\n'
