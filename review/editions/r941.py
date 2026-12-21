"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r941')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:94}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:98}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r941:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{相伴分次环与形式双态射}
\hypertarget{orig:IV.1:94}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r941:0:')+'\n'
