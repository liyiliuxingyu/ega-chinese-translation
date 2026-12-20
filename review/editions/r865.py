"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r865')


def reader(book):
    a=book.index(r'\subsection{诺特局部环中的参数系}')
    b=book.index(r'% END continuations/iv0_16_3.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r865:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{16}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{诺特局部环中的参数系}
\hypertarget{orig:IV.1:28}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r865:0:')+'\n'
