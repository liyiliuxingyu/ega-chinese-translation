"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r913')


def reader(book):
    a=book.index(r'\subsection{形式满态射与形式单态射}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:74}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r913:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式满态射与形式单态射}
\hypertarget{orig:IV.1:71}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r913:0:')+'\n'
