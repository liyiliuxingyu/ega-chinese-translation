"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r889')


def reader(book):
    a=book.index(r'\section{代数扩张的补充知识}')
    b=book.index(r'% END continuations/iv0_18_1.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r889:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{17}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{增广环的逆像}
\hypertarget{orig:IV.1:51}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r889:0:')+'\n'
